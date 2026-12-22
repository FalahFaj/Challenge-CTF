#!/bin/bash
# tulis flag (bisa dioverride via env FLAG) lalu jalankan service
printf '%s\n' "${FLAG:-LA26{h34p_k4nt1n_tc4ch3_p01s0n3d_ny4m_ny4m}}" > /home/ctf/flag.txt
chmod 444 /home/ctf/flag.txt
exec socat TCP-LISTEN:1337,reuseaddr,fork EXEC:./kantin_unej,stderr
