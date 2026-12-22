#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
gcc -fstack-protector-strong -Wl,-z,relro,-z,now -o rektorat_unej rektorat_unej.c
