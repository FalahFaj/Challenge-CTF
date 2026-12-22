# Writeup - Kantin Unej v2.0 (beta)

Bug: **Use-After-Free + double-free** (pointer tidak di-NULL). glibc 2.39 → **safe-linking**. Alur: free saat tcache kosong → leak `chunk>>12`; clear `key` via UAF-write → bypass cek double-free; free dua kali → tcache dup; encode ulang `fd` ke `&promo_handler`; malloc 2x → tulis alamat `win()`; pilih menu *promo*.
