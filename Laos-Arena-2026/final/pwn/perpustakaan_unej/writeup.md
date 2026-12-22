# Writeup - Perpustakaan Unej

Bug: stack overflow. **ret2libc** dua tahap: (1) leak `puts@got` via `pop rdi; ret` + `puts@plt`, kembali ke `main`; (2) hitung base libc, panggil `system('/bin/sh')`.
