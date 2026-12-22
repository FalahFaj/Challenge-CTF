#!/usr/bin/env python3
import struct
import zlib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_PNG = BASE_DIR / "holiday.png"
FLAG = "LA26{pixels_keep_secrets}"

def build_png():
    # Construct a minimal valid PNG image (64x64 blue holiday sky)
    width, height = 64, 64
    sig = b"\x89PNG\r\n\x1a\n"

    # IHDR
    ihdr_data = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    ihdr_crc = struct.pack(">I", zlib.crc32(b"IHDR" + ihdr_data) & 0xffffffff)
    ihdr = struct.pack(">I", len(ihdr_data)) + b"IHDR" + ihdr_data + ihdr_crc

    # IDAT (raw scanlines: 1 filter byte (0) + 64*3 RGB bytes)
    raw_scanlines = bytearray()
    for y in range(height):
        raw_scanlines.append(0)  # filter 0
        for x in range(width):
            raw_scanlines.extend([0x3a, 0x86, 0xff])  # sky blue
    idat_compressed = zlib.compress(bytes(raw_scanlines))
    idat_crc = struct.pack(">I", zlib.crc32(b"IDAT" + idat_compressed) & 0xffffffff)
    idat = struct.pack(">I", len(idat_compressed)) + b"IDAT" + idat_compressed + idat_crc

    # tEXt metadata chunk with a hint
    text_data = b"Comment\x00Holiday trip to Bali - Memories 2026"
    text_crc = struct.pack(">I", zlib.crc32(b"tEXt" + text_data) & 0xffffffff)
    text_chunk = struct.pack(">I", len(text_data)) + b"tEXt" + text_data + text_crc

    # IEND
    iend_crc = struct.pack(">I", zlib.crc32(b"IEND") & 0xffffffff)
    iend = struct.pack(">I", 0) + b"IEND" + iend_crc

    # Trailing data after IEND containing the secret flag
    trailing_payload = f"\n--- SECRET ATTACHMENT ---\nFLAG: {FLAG}\n".encode("utf-8")

    png_bytes = sig + ihdr + text_chunk + idat + iend + trailing_payload
    OUTPUT_PNG.write_bytes(png_bytes)
    print(f"[+] Created {OUTPUT_PNG} ({OUTPUT_PNG.stat().st_size} bytes)")

if __name__ == "__main__":
    build_png()
