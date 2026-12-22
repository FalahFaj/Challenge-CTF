#!/usr/bin/env python3
import os
import shutil
import subprocess
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_ZIP = BASE_DIR / "backup.zip"
FLAG = "LA26{old_backups_never_forget}"
PASSWORD = "K33p_Th1s_S4f3_Fr0m_Prying_Ey3s!"

def build_backup():
    staging = BASE_DIR / "_staging"
    if staging.exists():
        shutil.rmtree(staging)
    if OUTPUT_ZIP.exists():
        OUTPUT_ZIP.unlink()

    staging.mkdir(parents=True, exist_ok=True)

    # 1. Unencrypted files
    nginx_dir = staging / "etc" / "nginx" / "sites-enabled"
    nginx_dir.mkdir(parents=True, exist_ok=True)
    (nginx_dir / "portal.conf").write_text("""server {
    listen 80;
    server_name portal.internal.corp;
    root /var/www/internal-portal;
    index index.html auth.php;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location ~ \\.php$ {
        include fastcgi_params;
        fastcgi_pass unix:/run/php/php8.2-fpm.sock;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
    }

    location ~ /\\.(?!well-known).* {
        deny all;
    }
}
""")

    www_dir = staging / "var" / "www" / "internal-portal"
    www_dir.mkdir(parents=True, exist_ok=True)
    (www_dir / "index.html").write_text("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Internal Operations Portal</title>
</head>
<body>
    <h1>Internal Operations Portal</h1>
    <p>Notice: Migration to AWS GovCloud is scheduled for Q4.</p>
</body>
</html>
""")

    (www_dir / "auth.php").write_text("""<?php
require_once __DIR__ . '/vendor/autoload.php';

session_start();
if (!isset($_SESSION['user_id'])) {
    header("Location: /login.php");
    exit();
}
echo "Welcome back, " . htmlspecialchars($_SESSION['username']);
?>
""")

    # Hidden config with the leaked credential
    (www_dir / ".env.old").write_text(f"""# ==========================================
# Legacy Production Environment Configuration
# DO NOT COMMIT TO PUBLIC REPOSITORIES
# ==========================================
APP_NAME=CorpInternalPortal
APP_ENV=production
APP_KEY=base64:7kQ8+m2sC9x4P5v01RkK2J8Lm4Nx0O3Y1ZaBcDeFgHi=
APP_DEBUG=false

DB_CONNECTION=pgsql
DB_HOST=192.168.10.45
DB_PORT=5432
DB_DATABASE=corp_core_prod
DB_USERNAME=pg_backup_bot
DB_PASSWORD={PASSWORD}

REDIS_HOST=127.0.0.1
REDIS_PORT=6379
""")

    home_dir = staging / "home" / "sysadmin"
    home_dir.mkdir(parents=True, exist_ok=True)
    (home_dir / ".backup_policy.md").write_text("""# Backup & Archive Policy - Rev 3.2

1. Daily snapshots are taken automatically at 02:00 UTC.
2. Confidential directories (specifically `/secure_vault/`) must be encrypted.
3. According to SecOps SOP-44, the encryption passphrase for `/secure_vault/`
   is inherited directly from the legacy DB_PASSWORD defined in `/var/www/internal-portal/.env.old`.
4. Decryption keys must never be written in plain text in general logs.
""")

    # Add unencrypted files first
    unencrypted_files = [
        "etc/nginx/sites-enabled/portal.conf",
        "var/www/internal-portal/index.html",
        "var/www/internal-portal/auth.php",
        "var/www/internal-portal/.env.old",
        "home/sysadmin/.backup_policy.md",
    ]

    for rel_path in unencrypted_files:
        full_path = staging / rel_path
        # Use 7z to add file with relative path
        cmd = ["7z", "a", str(OUTPUT_ZIP), str(rel_path)]
        subprocess.run(cmd, cwd=staging, check=True, stdout=subprocess.DEVNULL)

    # 2. Encrypted files
    vault_dir = staging / "secure_vault"
    vault_dir.mkdir(parents=True, exist_ok=True)
    (vault_dir / ".flag.txt").write_text(f"""CONFIDENTIAL DISASTER RECOVERY ARTIFACT
Classification: STRICTLY CONFIDENTIAL

Evidence / Flag: {FLAG}
""")

    # Add encrypted file with password
    cmd = ["7z", "a", f"-p{PASSWORD}", str(OUTPUT_ZIP), "secure_vault/.flag.txt"]
    subprocess.run(cmd, cwd=staging, check=True, stdout=subprocess.DEVNULL)

    # 3. Add archive comment
    with zipfile.ZipFile(OUTPUT_ZIP, "a") as zf:
        zf.comment = (
            b"[CORP-SYSADMIN-ARCHIVE]\n"
            b"Snapshot version: v2.4-hotfix\n"
            b"Note: Sensitive vault entries are password-protected.\n"
            b"Recovery instructions & passphrases are archived in sysadmin configs.\n"
        )

    # Clean up staging
    shutil.rmtree(staging)
    print(f"[+] Created {OUTPUT_ZIP} ({OUTPUT_ZIP.stat().st_size} bytes)")

if __name__ == "__main__":
    build_backup()
