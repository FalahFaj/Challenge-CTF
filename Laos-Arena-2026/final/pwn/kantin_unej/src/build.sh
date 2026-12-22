#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
gcc -no-pie -fno-stack-protector -Wl,-z,relro,-z,now -o kantin_unej kantin_unej.c
