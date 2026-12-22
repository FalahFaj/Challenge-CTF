# Rektorat Unej - Portal Pengangkatan Rektor

Portal pengangkatan rektor. Mitigasi: **PIE + Stack Canary + NX + Full RELRO + seccomp** (execve diblokir). Bukan sekadar dapat shell — kamu harus membaca flag tanpa `execve`.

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
