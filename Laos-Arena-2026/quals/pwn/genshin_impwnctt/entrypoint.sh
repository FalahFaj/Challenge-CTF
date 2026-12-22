#!/bin/bash
# tulis flag (bisa dioverride via env FLAG) lalu jalankan service
printf '%s\n' "${FLAG:-LA26{mihoyo_pun_m3mberikan_hadiah_ke_kamu}}" > /home/ctf/flag.txt
chmod 444 /home/ctf/flag.txt
exec socat TCP-LISTEN:1337,reuseaddr,fork EXEC:./genshin_impwnct,stderr
