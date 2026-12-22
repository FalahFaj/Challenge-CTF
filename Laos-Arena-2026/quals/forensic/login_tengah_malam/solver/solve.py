#!/usr/bin/env python3
import base64
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = next((p for p in [BASE_DIR / "access.log", BASE_DIR.parent / "dist" / "access.log"] if p.exists()), BASE_DIR / "access.log")


def solve():
    content = LOG_PATH.read_text()
    match = re.search(r"token=([A-Za-z0-9_-]+)", content)
    assert match, "Encoded token not found in suspicious access log request!"
    encoded = match.group(1)
    padded = encoded + "=" * (-len(encoded) % 4)
    flag = base64.urlsafe_b64decode(padded).decode()
    print(f"[+] Decoded flag: {flag}")
    assert flag == "LA26{midnight_logs_tell_all}"
    print("[SUCCESS] Challenge 2 solved successfully!")


if __name__ == "__main__":
    solve()
