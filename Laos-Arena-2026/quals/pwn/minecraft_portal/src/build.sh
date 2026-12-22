#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
gcc -no-pie -fno-stack-protector -o minecraft_portal minecraft_portal.c
