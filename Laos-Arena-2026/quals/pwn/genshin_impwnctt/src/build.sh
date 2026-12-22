#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
gcc -no-pie -fno-stack-protector -o genshin_impwnct genshin_impwnct.c
