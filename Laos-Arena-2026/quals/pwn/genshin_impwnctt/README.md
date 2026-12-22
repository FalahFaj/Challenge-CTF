# PWN RPG: Genshin Impwnctt

Selamat datang di **PWN RPG**! Kalahkan boss `Ronova` yang HP-nya nyaris tak terbatas. Ada celah di sistem anti-cheat-nya — bacalah `dist/genshin_impwnct` dan temukan cara menang.

## Target

- Koneksi: `nc <host> <port>` (diberikan oleh panitia)
- Binary tersedia di folder `dist/`

## Aturan

- Jangan serang infrastruktur di luar container challenge.
- Format Flag: `LA26{...}`

## Struktur

- `dist/` — file yang dibagikan ke peserta
- `src/` — source code + `build.sh`
- `solver/` — solver referensi (panitia)
- `Dockerfile`, `entrypoint.sh`, `docker-compose.yml` — deployment
