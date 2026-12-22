#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys


def get_conn():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    server_path = os.path.join(base_dir, "src", "server.py")
    return subprocess.Popen(
        [sys.executable, "-u", server_path],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )


def recvuntil(proc, marker):
    buf = ""
    while not buf.endswith(marker):
        ch = proc.stdout.read(1)
        if not ch:
            break
        buf += ch
    return buf


def send_op(proc, op, wait_for=None):
    recvuntil(proc, "Enter JSON: ")
    proc.stdin.write(json.dumps(op) + "\n")
    proc.stdin.flush()
    if wait_for is None:
        resp = proc.stdout.readline().strip()
    else:
        resp = recvuntil(proc, wait_for)
    if "error" in resp:
        raise RuntimeError(f"Operation error: {resp}")
    return resp


def solve():
    proc = get_conn()

    for rnd in range(1, 17):
        # Pack 6 values (x0, y0, x1, y1, x2, y2) into a 48-bit IEEE-754 mantissa
        # x_i: 4-bit (1..15), y_i: 12-bit (1..3615)
        shifts = [
            ("x", 0, 2.0 ** 0, 10),
            ("y", 0, 2.0 ** -12, 11),
            ("x", 1, 2.0 ** -16, 12),
            ("y", 1, 2.0 ** -28, 13),
            ("x", 2, 2.0 ** -32, 14),
            ("y", 2, 2.0 ** -44, 15),
        ]

        for src, idx, c, dst_idx in shifts:
            send_op(proc, {
                "operation": "mult_const",
                "source": src,
                "index": idx,
                "const": c,
                "destination": "x",
                "dest_index": dst_idx,
            })

        send_op(proc, {
            "operation": "add",
            "source": ["x", "x"],
            "source_index1": 10,
            "source_index2": 11,
            "destination": "x",
            "dest_index": 20,
        })
        for idx in range(12, 16):
            send_op(proc, {
                "operation": "add",
                "source": ["x", "x"],
                "source_index1": 20,
                "source_index2": idx,
                "destination": "x",
                "dest_index": 20,
            })

        resp = send_op(
            proc,
            {"operation": "submit", "source": "x", "index": 20},
            wait_for='{"y" : number }',
        )

        v_str = re.search(r"submitted is:\s*([0-9.eE+-]+)", resp).group(1)
        R = int(re.search(r"random number\s*(\d+)", resp).group(1))

        packed = int(round(float(v_str) * (2 ** 44)))

        y2 = packed & 0xFFF
        packed >>= 12
        x2 = packed & 0xF
        packed >>= 4
        y1 = packed & 0xFFF
        packed >>= 12
        x1 = packed & 0xF
        packed >>= 4
        y0 = packed & 0xFFF
        packed >>= 12
        x0 = packed & 0xF

        # Solve quadratic system y = a*x^2 + b*x + c
        a = b = c = None
        for ca in range(1, 16):
            for cb in range(1, 16):
                for cc in range(1, 16):
                    if (
                        ca * (x0 ** 2) + cb * x0 + cc == y0
                        and ca * (x1 ** 2) + cb * x1 + cc == y1
                        and ca * (x2 ** 2) + cb * x2 + cc == y2
                    ):
                        a, b, c = ca, cb, cc
                        break
                if a is not None:
                    break
            if a is not None:
                break

        assert a is not None, f"Failed to interpolate: {(x0, y0)}, {(x1, y1)}, {(x2, y2)}"
        ans = a * (R ** 2) + b * R + c
        print(f"[*] Round {rnd:2d}/16: F(x) = {a}x^2 + {b}x + {c} | R={R} -> {ans}")
        proc.stdin.write(json.dumps({"y": ans}) + "\n")
        proc.stdin.flush()

    final_out = proc.stdout.read().strip()
    print(f"[+] Server output: {final_out}")
    assert "LA26{" in final_out, "Flag was not received!"
    proc.wait()


if __name__ == "__main__":
    solve()
