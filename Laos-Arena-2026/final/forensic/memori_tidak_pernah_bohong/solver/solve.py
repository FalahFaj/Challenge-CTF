#!/usr/bin/env python3
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MEM_PATH = next((p for p in [BASE_DIR / "memory.raw", BASE_DIR.parent / "dist" / "memory.raw"] if p.exists()), BASE_DIR / "memory.raw")
FLAG_RE = re.compile(rb"LA26\{[a-zA-Z0-9_]+\}")


def solve():
    data = MEM_PATH.read_bytes()
    assert b"svchost.exe" in data and ("Windows\\Temp\\svchost.exe".encode("utf-16le") in data or b"Windows\\Temp\\svchost.exe" in data), "Suspicious process context not found"
    match = FLAG_RE.search(data)
    assert match, "Flag not found in memory image"
    flag = match.group().decode()
    print(f"[+] Suspicious Temp process found; recovered flag: {flag}")
    assert flag == "LA26{volatile_evidence_matters}"
    print("[SUCCESS] Challenge 5 solved successfully!")


if __name__ == "__main__":
    solve()
