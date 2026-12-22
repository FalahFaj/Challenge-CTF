#!/usr/bin/env python3
import base64
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_LOG = BASE_DIR / "access.log"
FLAG = "LA26{midnight_logs_tell_all}"


def build_log():
    token = base64.urlsafe_b64encode(FLAG.encode()).decode().rstrip("=")
    lines = [
        '192.168.1.10 - - [08/Oct/2026:23:45:12 +0700] "GET /index.html HTTP/1.1" 200 4521 "https://example.com" "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"',
        '192.168.1.12 - - [08/Oct/2026:23:48:30 +0700] "GET /static/css/style.css HTTP/1.1" 200 1204 "https://example.com" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"',
        '192.168.1.14 - - [08/Oct/2026:23:52:19 +0700] "GET /api/v1/health HTTP/1.1" 200 52 "-" "curl/7.88.1"',
        '192.168.1.20 - - [08/Oct/2026:23:55:04 +0700] "POST /api/v1/auth/login HTTP/1.1" 401 120 "-" "Mozilla/5.0 (X11; Linux x86_64)"',
        '192.168.1.20 - - [08/Oct/2026:23:56:45 +0700] "POST /api/v1/auth/login HTTP/1.1" 401 120 "-" "Mozilla/5.0 (X11; Linux x86_64)"',
        '10.240.0.99 - - [09/Oct/2026:00:01:14 +0700] "GET /admin/debug.php?cmd=whoami HTTP/1.1" 404 182 "-" "sqlmap/1.7.2#stable"',
        f'10.240.0.99 - - [09/Oct/2026:00:02:30 +0700] "POST /internal/api/system/dump?token={token} HTTP/1.1" 200 9820 "-" "Custom-Exfil-Client/0.9 (NightRider)"',
        '192.168.1.15 - - [09/Oct/2026:00:05:22 +0700] "GET /favicon.ico HTTP/1.1" 200 1150 "https://example.com" "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"',
        '192.168.1.10 - - [09/Oct/2026:00:10:05 +0700] "GET /dashboard HTTP/1.1" 302 0 "https://example.com" "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"',
    ]
    OUTPUT_LOG.write_text("\n".join(lines) + "\n")
    print(f"[+] Created {OUTPUT_LOG} ({OUTPUT_LOG.stat().st_size} bytes)")


if __name__ == "__main__":
    build_log()
