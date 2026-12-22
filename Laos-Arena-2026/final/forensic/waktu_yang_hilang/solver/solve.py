#!/usr/bin/env python3
import re
import struct
import zlib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
E01_PATH = next((p for p in [BASE_DIR / "disk.E01", BASE_DIR.parent / "dist" / "disk.E01"] if p.exists()), BASE_DIR / "disk.E01")


def extract_raw_from_e01(path):
    with path.open("rb") as f:
        assert f.read(13).startswith(b"EVF\x09\x0d\x0a\xff\x00"), "Invalid EWF image"
        chunks = []
        while True:
            desc = f.read(76)
            if len(desc) < 76:
                break
            kind = desc[:16].rstrip(b"\0").decode("ascii", "ignore")
            next_offset, _ = struct.unpack("<QQ", desc[16:32])
            if kind == "table":
                count = struct.unpack("<I", f.read(24)[:4])[0]
                entries = [struct.unpack("<I", f.read(4))[0] for _ in range(count)]
                for index, entry in enumerate(entries):
                    start = entry & 0x7FFFFFFF
                    end = (entries[index + 1] & 0x7FFFFFFF) if index + 1 < count else next_offset
                    f.seek(start)
                    compressed = f.read(end - start)
                    chunks.append(zlib.decompress(compressed) if entry & 0x80000000 else compressed[:-4])
                f.seek(next_offset)
            elif kind == "done":
                break
            else:
                f.seek(next_offset)
        return b"".join(chunks)


def solve():
    raw_disk = extract_raw_from_e01(E01_PATH)
    print(f"[+] Read forensic image ({len(raw_disk)} bytes)")
    original = re.search(rb"Current system timezone is '([^']+)'", raw_disk)
    changed = re.search(rb"Changed local time zone to '([^']+)'", raw_disk)
    assert original and changed, "Timezone evidence not found"
    print(f"[+] Original timezone: {original.group(1).decode()}")
    print(f"[!] Changed timezone: {changed.group(1).decode()}")
    evidence = re.search(rb"\[INCIDENT EXFILTRATION RECORD\].*?(LA26\{[^}]+\})", raw_disk, re.DOTALL)
    assert evidence, "Deleted evidence artifact not found"
    flag = evidence.group(1).decode()
    print(f"[+] Recovered deleted artifact flag: {flag}")
    assert flag == "LA26{timestamps_need_context}"
    print("[SUCCESS] Challenge 6 solved successfully!")


if __name__ == "__main__":
    solve()
