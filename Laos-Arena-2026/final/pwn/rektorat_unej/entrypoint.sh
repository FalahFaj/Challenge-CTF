#!/bin/bash
# tulis flag (bisa dioverride via env FLAG) lalu jalankan service
printf '%s\n' "${FLAG:-LA26{r3kt0r4t_pwn3d_0RW_m4st3r_gg}}" > /home/ctf/flag.txt
chmod 444 /home/ctf/flag.txt
exec socat TCP-LISTEN:1337,reuseaddr,fork EXEC:./rektorat_unej,stderr
