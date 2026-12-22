#!/bin/bash
# tulis flag (bisa dioverride via env FLAG) lalu jalankan service
printf '%s\n' "${FLAG:-LA26{s1st3r_c4n4ry_byp4ss3d_r3t2l1bc}}" > /home/ctf/flag.txt
chmod 444 /home/ctf/flag.txt
exec socat TCP-LISTEN:1337,reuseaddr,fork EXEC:./sister_unej,stderr
