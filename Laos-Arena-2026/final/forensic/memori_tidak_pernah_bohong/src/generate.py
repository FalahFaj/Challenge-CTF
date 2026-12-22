#!/usr/bin/env python3
import os
import struct
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_MEM = BASE_DIR / "memory.raw"
FLAG = "LA26{volatile_evidence_matters}"

def build_memory():
    # 16 MB raw memory image
    size = 16 * 1024 * 1024
    mem = bytearray(size)

    DTB_PHYS = 0x1A0000
    KUSER_PHYS = 0x1A1000
    PDPT_PHYS = 0x1A2000
    PD_PHYS = 0x1A3000
    PT_PHYS = 0x1A4000
    KERN_PDPT_PHYS = 0x1A5000
    KERN_PD_PHYS = 0x1A6000
    KERNEL_PHYS = 0x200000
    KERN_VIRT = 0xFFFFF80002600000

    # 1. Setup KUSER_SHARED_DATA (NtMajorVersion = 10)
    struct.pack_into('<I', mem, KUSER_PHYS + 0x26C, 10)

    # 2. Setup Page Tables (x86_64 4-level paging)
    # Self-referential PML4 entry at 0x1ED (0xF68)
    struct.pack_into('<Q', mem, DTB_PHYS + 0x1ED * 8, DTB_PHYS | 0x63)
    # Map 0xFFFFF78000000000 (KUSER_SHARED_DATA kernel)
    struct.pack_into('<Q', mem, DTB_PHYS + 0x1EF * 8, PDPT_PHYS | 0x63)
    # Map 0x7FFE0000 (KUSER_SHARED_DATA user)
    struct.pack_into('<Q', mem, DTB_PHYS + 0 * 8, PDPT_PHYS | 0x63)

    struct.pack_into('<Q', mem, PDPT_PHYS + 0x1E0 * 8, PD_PHYS | 0x63)
    struct.pack_into('<Q', mem, PDPT_PHYS + 0 * 8, PD_PHYS | 0x63)
    struct.pack_into('<Q', mem, PD_PHYS + 0 * 8, PT_PHYS | 0x63)
    struct.pack_into('<Q', mem, PT_PHYS + 0x1FE * 8, KUSER_PHYS | 0x63)
    struct.pack_into('<Q', mem, PT_PHYS + 0 * 8, KUSER_PHYS | 0x63)

    # Map KERN_VIRT (0xFFFFF80002600000)
    struct.pack_into('<Q', mem, DTB_PHYS + 0x1F0 * 8, KERN_PDPT_PHYS | 0x63)
    struct.pack_into('<Q', mem, KERN_PDPT_PHYS + 0 * 8, KERN_PD_PHYS | 0x63)
    # Map 8 x 2MB pages (16MB physical space)
    for i in range(8):
        phys_addr = KERNEL_PHYS + i * 0x200000
        struct.pack_into('<Q', mem, KERN_PD_PHYS + (0x13 + i) * 8, phys_addr | 0x83)

    # Place KDBG tag for Volatility pdbscan
    KDBG_PHYS = 0x1B0000
    mem[KDBG_PHYS : KDBG_PHYS + 4] = b'KDBG'
    struct.pack_into('<Q', mem, KDBG_PHYS + 8, KERN_VIRT)

    # Place Kernel PE header
    mem[KERNEL_PHYS : KERNEL_PHYS + 2] = b'MZ'
    struct.pack_into('<I', mem, KERNEL_PHYS + 0x3C, 0x80)
    mem[KERNEL_PHYS + 0x80 : KERNEL_PHYS + 0x84] = b'PE\x00\x00'

    # CodeView RSDS debug directory entry
    guid_bytes = bytes.fromhex('d81ff3004826edc81a4426dffc56a424')
    age = 1
    pdb_path = b'ntkrnlmp.pdb\x00'
    rsds_offset = KERNEL_PHYS + 0x1000
    rsds = b'RSDS' + guid_bytes + struct.pack('<I', age) + pdb_path
    mem[rsds_offset : rsds_offset + len(rsds)] = rsds

    # 3. Setup PsActiveProcessHead
    HEAD_OFFSET = 4248448  # 0x40D380
    HEAD_PHYS = KERNEL_PHYS + HEAD_OFFSET
    HEAD_VIRT = KERN_VIRT + HEAD_OFFSET

    # Process structure: PID, PPID, ImageFileName, CommandLine
    procs_data = [
        (4, 0, 'System', ''),
        (340, 4, 'smss.exe', r'\SystemRoot\System32\smss.exe'),
        (488, 340, 'csrss.exe', r'%SystemRoot%\system32\csrss.exe ObjectDirectory=\Windows SharedSection=1024,20480,768'),
        (552, 340, 'wininit.exe', 'wininit.exe'),
        (620, 552, 'services.exe', r'C:\Windows\system32\services.exe'),
        (640, 552, 'lsass.exe', r'C:\Windows\system32\lsass.exe'),
        (892, 620, 'svchost.exe', r'C:\Windows\system32\svchost.exe -k DcomLaunch -p'),
        (1240, 620, 'explorer.exe', r'C:\Windows\Explorer.EXE'),
        (2048, 1240, 'cmd.exe', r'"C:\Windows\system32\cmd.exe"'),
        (2816, 2048, 'powershell.exe', 'powershell.exe -ExecutionPolicy Bypass -NoProfile'),
        # Suspicious process: svchost.exe spawned under powershell.exe instead of services.exe!
        (3940, 2816, 'svchost.exe', rf'C:\Windows\Temp\svchost.exe -k netsvcs -p --token={FLAG}')
    ]

    proc_base_phys = KERNEL_PHYS + 0x500000
    proc_base_virt = KERN_VIRT + 0x500000
    proc_size = 0x2000

    proc_links = []
    for i, (pid, ppid, name, cmd) in enumerate(procs_data):
        p_phys = proc_base_phys + i * proc_size
        p_virt = proc_base_virt + i * proc_size
        link_virt = p_virt + 744  # ActiveProcessLinks
        proc_links.append((p_phys, p_virt, link_virt))

    # Link head to processes
    first_link = proc_links[0][2]
    last_link = proc_links[-1][2]
    struct.pack_into('<QQ', mem, HEAD_PHYS, first_link, last_link)

    # Populate EPROCESS structs
    for i, (pid, ppid, name, cmd) in enumerate(procs_data):
        p_phys, p_virt, link_virt = proc_links[i]
        prev_link = HEAD_VIRT if i == 0 else proc_links[i - 1][2]
        next_link = HEAD_VIRT if i == len(procs_data) - 1 else proc_links[i + 1][2]

        struct.pack_into('<Q', mem, p_phys + 40, DTB_PHYS)
        struct.pack_into('<Q', mem, p_phys + 736, pid)
        struct.pack_into('<QQ', mem, p_phys + 744, next_link, prev_link)
        struct.pack_into('<Q', mem, p_phys + 776, 133728000000000000 + i * 10000000)
        struct.pack_into('<Q', mem, p_phys + 992, ppid)
        name_bytes = name.encode('ascii')[:15].ljust(15, b'\x00')
        mem[p_phys + 1104 : p_phys + 1104 + 15] = name_bytes
        struct.pack_into('<QQ', mem, p_phys + 1160, KERN_VIRT, KERN_VIRT)
        struct.pack_into('<I', mem, p_phys + 1176, 2)

        # Setup PEB & CommandLine
        peb_phys = p_phys + 0x1000
        peb_virt = p_virt + 0x1000
        struct.pack_into('<Q', mem, p_phys + 1016, peb_virt)

        if cmd:
            params_phys = peb_phys + 0x200
            params_virt = peb_virt + 0x200
            struct.pack_into('<Q', mem, peb_phys + 32, params_virt)

            cmd_utf16 = cmd.encode('utf-16le')
            buf_phys = params_phys + 0x200
            buf_virt = params_virt + 0x200
            mem[buf_phys : buf_phys + len(cmd_utf16)] = cmd_utf16
            struct.pack_into('<HHIQ', mem, params_phys + 112, len(cmd_utf16), len(cmd_utf16) + 2, 0, buf_virt)

    # 4. Add network / connection artifact strings in memory
    net_artifact = (
        b"[NETSCAN-EVIDENCE]\n"
        b"ESTABLISHED TCP 192.168.1.137:49812 -> 198.51.100.89:4444 (PID 3940: svchost.exe)\n"
        b"C2 Channel beacon interval: 15s\n"
        b"Payload command string: svchost.exe --token=" + FLAG.encode('ascii') + b"\n"
    )
    net_offset = KERNEL_PHYS + 0x700000
    mem[net_offset : net_offset + len(net_artifact)] = net_artifact

    OUTPUT_MEM.write_bytes(mem)
    print(f"[+] Created {OUTPUT_MEM} ({OUTPUT_MEM.stat().st_size} bytes)")

if __name__ == "__main__":
    build_memory()
