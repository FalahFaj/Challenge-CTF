# Ransomeware — Writeup

## Analisis

File yang diberikan:

- `handout/task.pyc`
- `handout/flag.enc`

`task.pyc` adalah bytecode Python 3.10. Setelah didecompile, alurnya:

1. Memulihkan material dari konstanta `BLOB`.
2. Membuat key dan IV menggunakan SHA-256 dan MD5.
3. Mendekripsi `flag.enc` menggunakan AES-128-CBC.

Fungsi pemulihan material:

```python
BLOB = bytes.fromhex("1c16d0a45f552ddf0b7e681816eda587")

def recover(blob):
    out = bytearray(len(blob))
    for i, b in enumerate(blob):
        x = (b - 23) & 0xff
        x ^= (i * 45 + 113) & 0xff
        out[len(blob) - 1 - i] = x
    return bytes(out)
```

Hasilnya:

```text
material = dilraba-dilmurat
```

Key dan IV dibuat dengan:

```python
a = hashlib.sha256(material).digest()
b = hashlib.sha256(material[::-1] + a).digest()

key = b[:16]
iv = hashlib.md5(a + b[:8]).digest()
```

Nilai yang diperoleh:

```text
key = 0907e193c7aed2c4b4858a3d1a5cbfce
iv  = 5d63bb2709f653640bbe95442e323567
```

Dekripsi:

```python
from pathlib import Path
from Crypto.Cipher import AES

key = bytes.fromhex("0907e193c7aed2c4b4858a3d1a5cbfce")
iv = bytes.fromhex("5d63bb2709f653640bbe95442e323567")

ciphertext = Path("handout/flag.enc").read_bytes()
plaintext = AES.new(key, AES.MODE_CBC, iv).decrypt(ciphertext)

padding = plaintext[-1]
Path("flag.png").write_bytes(plaintext[:-padding])
```

## Extract File


flag.png menyuruh untuk menemukan gambar terakhir, dari binwalk kita tahu bahwa ada jpeg di dalam gambar ini. jadi kita extract.

Pada gambar JPEG terdapat flag:

```text
LA26{B4C0T_H4H4H4H4}
```

