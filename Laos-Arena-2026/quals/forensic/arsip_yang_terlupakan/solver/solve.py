#!/usr/bin/env python3
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ZIP_PATH = next((p for p in [BASE_DIR / "backup.zip", BASE_DIR.parent / "dist" / "backup.zip"] if p.exists()), BASE_DIR / "backup.zip")

def solve():
    # 1. Read ZIP comment & list files
    with zipfile.ZipFile(ZIP_PATH, 'r') as zf:
        comment = zf.comment.decode('utf-8', errors='ignore')
        print(f"[*] ZIP Comment:\n{comment}")
        file_list = zf.namelist()
        print(f"[*] File list: {file_list}")

        # 2. Read unencrypted config file (.env.old)
        env_content = zf.read("var/www/internal-portal/.env.old").decode('utf-8')
        match = re.search(r"DB_PASSWORD=([^\r\n]+)", env_content)
        assert match, "DB_PASSWORD not found in .env.old!"
        password = match.group(1).strip()
        print(f"[+] Found password from unencrypted config: {password}")

    # 3. Extract encrypted vault file using password
    with tempfile.TemporaryDirectory() as td:
        res_pw = subprocess.run(["7z", "x", f"-p{password}", "-y", f"-o{td}", str(ZIP_PATH), "secure_vault/.flag.txt"],
                                capture_output=True, text=True)
        flag_file = Path(td) / "secure_vault" / ".flag.txt"
        assert flag_file.exists(), f"Failed to extract flag: {res_pw.stderr}"
        
        flag_content = flag_file.read_text()
        flag_match = re.search(r"LA26\{[^}]+\}", flag_content)
        assert flag_match, "Flag pattern not found!"
        flag = flag_match.group(0)
        print(f"[+] Recovered flag: {flag}")
        assert flag == "LA26{old_backups_never_forget}", f"Mismatch: {flag}"
        print("[SUCCESS] Challenge 3 solved successfully!")

if __name__ == "__main__":
    solve()
