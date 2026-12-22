#!/usr/bin/env python3
import os
import sys


def load_tome() -> str:
    if "FLAG" in os.environ and os.environ["FLAG"].strip():
        return os.environ["FLAG"].strip()
    if os.path.exists("flag.txt"):
        with open("flag.txt", "r", encoding="utf-8") as f:
            return f.read().strip()
    return "LA26{utsuwa_kasane_kishimu_ori_48_byte_static_ascii_vessels_in_the_abyssal_hymn}"


def main() -> None:
    tome = load_tome()
    print("==========================================================", flush=True)
    print("          『 Abyssal Hymn 』 - The Forbidden Tome         ", flush=True)
    print("   霧の夢に眠る綿津見  |  器重ね 軋む檻 (Vessels Piled High) ", flush=True)
    print("==========================================================", flush=True)
    print("Magic pages open wide, spilling secrets from inside...", flush=True)
    print("Chain your vessels with '|' across the cycle of reincarnation.\n", flush=True)

    for _ in range(2048):
        try:
            sys.stdout.write("hymn> ")
            sys.stdout.flush()
            line = sys.stdin.readline()
            if not line:
                break
            line = line.rstrip("\r\n")
        except EOFError:
            break

        vessel = tome
        try:
            for chant in line.split("|"):
                if "{" not in chant:
                    raise ValueError("An empty vessel holds no soul.")
                vessel = chant.format(vessel)
            print("The Ancient Ones nod in silence...", flush=True)
        except Exception:
            print("The vessel shatters into the crimson abyss...", flush=True)


if __name__ == "__main__":
    main()
