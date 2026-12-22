#!/bin/bash
# tulis flag (bisa dioverride via env FLAG) lalu jalankan service
printf '%s\n' "${FLAG:-LA26{you_entered_nether_dimension!!_what_about_next_dimension?}}" > /home/ctf/flag.txt
chmod 444 /home/ctf/flag.txt
exec socat TCP-LISTEN:1337,reuseaddr,fork EXEC:./minecraft_portal,stderr
