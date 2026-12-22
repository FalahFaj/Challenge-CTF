# Writeup - SISTER Unej - Portal Konsultasi Dosen Wali

Bug 1: format string (`printf(message)`) → leak **stack canary** (`%15$p`). Bug 2: stack overflow. Gabungkan: restore canary, lalu ret2libc (leak `puts@got` → `system('/bin/sh')`).
