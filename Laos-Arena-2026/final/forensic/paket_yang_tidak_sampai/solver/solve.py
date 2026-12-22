#!/usr/bin/env python3
"""Solve the DNS exercise with only Python's standard library."""
import base64
import struct
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PCAPNG_PATH = next((p for p in [BASE_DIR / "capture.pcapng", BASE_DIR.parent / "dist" / "capture.pcapng"] if p.exists()), BASE_DIR / "capture.pcapng")
DOMAIN = b"stage.exfil-channel.net"


def dns_name(payload, offset):
    labels = []
    while offset < len(payload):
        size = payload[offset]
        offset += 1
        if size == 0:
            break
        if size & 0xC0 or offset + size > len(payload):
            return b"", offset
        labels.append(payload[offset:offset + size])
        offset += size
    return b".".join(labels), offset


def query_names(path):
    data = path.read_bytes()
    endian = "<" if data[8:12] == b"\x4d\x3c\x2b\x1a" else ">"
    offset = 0
    names = []
    while offset + 12 <= len(data):
        block_type, block_len = struct.unpack_from(endian + "II", data, offset)
        if block_len < 12 or offset + block_len > len(data):
            break
        if block_type == 0x00000006:  # Enhanced Packet Block
            packet = data[offset + 28:offset + block_len - 4]
            if len(packet) >= 42 and packet[12:14] == b"\x08\x00":  # Ethernet/IPv4
                ihl = (packet[14] & 0x0F) * 4
                ip = 14
                if packet[ip + 9] == 17:
                    udp = ip + ihl
                    if struct.unpack_from(">H", packet, udp + 2)[0] == 53:
                        dns = udp + 8
                        if dns + 13 <= len(packet) and packet[dns + 2] & 0x80 == 0:
                            name, _ = dns_name(packet, dns + 12)
                            names.append(name)
        offset += block_len
    return names


def solve():
    chunks = []
    for name in query_names(PCAPNG_PATH):
        suffix = b"." + DOMAIN
        if name.endswith(suffix):
            chunks.append(name[:-len(suffix)].decode())
    assert chunks, "No exfiltration DNS queries found!"
    encoded = "".join(chunks)
    flag = base64.b32decode(encoded + "=" * (-len(encoded) % 8)).decode()
    print(f"[+] Decoded flag: {flag}")
    assert flag == "LA26{dns_packets_carry_data}"
    print("[SUCCESS] Challenge 4 solved successfully!")


if __name__ == "__main__":
    solve()
