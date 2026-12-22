# Minecraft Portal Dimension

Kamu menemukan portal *Nether* yang belum dinyalakan. Bisakah kamu menyalakannya dan membuka dimensi berikutnya?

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
