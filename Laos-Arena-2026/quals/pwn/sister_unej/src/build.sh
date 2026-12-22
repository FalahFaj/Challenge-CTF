#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
gcc -no-pie -o sister_unej sister_unej.c
