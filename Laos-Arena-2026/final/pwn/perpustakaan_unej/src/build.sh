#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
gcc -no-pie -fno-stack-protector -o perpustakaan_unej perpustakaan_unej.c
