#!/usr/bin/env python3
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PNG_PATH = next((p for p in [BASE_DIR / "holiday.png", BASE_DIR.parent / "dist" / "holiday.png"] if p.exists()), BASE_DIR / "holiday.png")

def solve():
    data = PNG_PATH.read_bytes()
    iend_pos = data.find(b"IEND")
    assert iend_pos != -1, "IEND marker not found!"
    trailing = data[iend_pos + 8:]  # 4 bytes 'IEND' + 4 bytes CRC
    match = re.search(r"LA26\{[^}]+\}", trailing.decode('utf-8', errors='ignore'))
    assert match, "Flag not found in trailing data!"
    flag = match.group(0)
    print(f"[+] Found flag: {flag}")
    assert flag == "LA26{pixels_keep_secrets}", f"Mismatch: {flag}"
    print("[SUCCESS] Challenge 1 solved successfully!")

if __name__ == "__main__":
    solve()
