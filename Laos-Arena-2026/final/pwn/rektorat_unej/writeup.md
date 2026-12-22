# Writeup - Rektorat Unej - Portal Pengangkatan Rektor

Bug 1: format string → leak **canary** (`%15$p`), **base PIE** (`%17$p`−0x14ef), **base libc** (`%19$p`−0x2a1ca). Bug 2: stack overflow. Karena seccomp memblokir `execve`, lakukan **ROP open/read/write (ORW)** memakai gadget libc (`mov rdx, rbx` untuk set `rdx`).
