#!/usr/bin/env python3
import sys
from pathlib import Path

# Ensure venv packages are accessible if running with system python
venv_path = Path("/tmp/opencode/forensics-env/lib/python3.14/site-packages")
if venv_path.exists() and str(venv_path) not in sys.path:
    sys.path.insert(0, str(venv_path))

import base64
import time
from scapy.all import IP, UDP, DNS, DNSQR, DNSRR, wrpcapng, Ether

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_PCAPNG = BASE_DIR / "capture.pcapng"
FLAG = b"LA26{dns_packets_carry_data}"

def build_pcapng():
    # 1. Base32 encode the flag
    b32_data = base64.b32encode(FLAG).decode('utf-8')
    # "JRATENT3MRXHGX3QMFRWWZLUONPWGYLSOJ4V6ZDBORQX2==="
    
    # Split into chunks of 8 characters
    chunk_size = 8
    chunks = [b32_data[i:i + chunk_size] for i in range(0, len(b32_data), chunk_size)]
    
    c2_domain = "stage.exfil-channel.net"
    host_ip = "192.168.1.137"
    dns_server_ip = "192.168.1.1"
    host_mac = "00:1a:2b:3c:4d:5e"
    router_mac = "00:50:56:c0:00:08"

    packets = []
    base_time = 1728390000.0  # realistic timestamp

    # Helper to add DNS request and response
    def add_dns_exchange(qname, qtype="A", rdata="192.168.1.200", tx_id=0x1000, delay=0.05):
        nonlocal base_time
        base_time += delay
        req = Ether(src=host_mac, dst=router_mac) / \
              IP(src=host_ip, dst=dns_server_ip) / \
              UDP(sport=54321, dport=53) / \
              DNS(id=tx_id, qr=0, opcode=0, rd=1, qd=DNSQR(qname=qname, qtype=qtype))
        req.time = base_time
        packets.append(req)

        base_time += 0.02
        resp = Ether(src=router_mac, dst=host_mac) / \
               IP(src=dns_server_ip, dst=host_ip) / \
               UDP(sport=53, dport=54321) / \
               DNS(id=tx_id, qr=1, opcode=0, rd=1, ra=1, rcode=0,
                   qd=DNSQR(qname=qname, qtype=qtype),
                   an=DNSRR(rrname=qname, type=qtype, rdata=rdata, ttl=300))
        resp.time = base_time
        packets.append(resp)

    # Background normal DNS queries
    background_queries = [
        ("connectivitycheck.gstatic.com", "142.250.190.3"),
        ("ubuntu.pool.ntp.org", "185.125.190.58"),
        ("api.github.com", "140.82.121.6"),
        ("internal-gateway.corp.local", "192.168.1.1"),
        ("update.microsoft.com", "20.112.52.29"),
    ]

    for qname, rdata in background_queries[:2]:
        add_dns_exchange(qname, rdata=rdata, tx_id=0x1100 + len(packets))

    # Attacker DNS exfiltration queries in order
    for idx, chunk in enumerate(chunks, 1):
        qname = f"{chunk}.{c2_domain}"
        add_dns_exchange(qname, rdata="127.0.0.1", tx_id=0x2000 + idx, delay=0.35)

    # Some trailing background noise
    for qname, rdata in background_queries[2:]:
        add_dns_exchange(qname, rdata=rdata, tx_id=0x3100 + len(packets))

    wrpcapng(str(OUTPUT_PCAPNG), packets)
    print(f"[+] Created {OUTPUT_PCAPNG} with {len(packets)} packets ({OUTPUT_PCAPNG.stat().st_size} bytes)")

if __name__ == "__main__":
    build_pcapng()
