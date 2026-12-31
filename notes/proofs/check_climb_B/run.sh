#!/bin/sh
# reader B's check of ../climb_B_31dec.md (about 20 seconds, 4 threads)
cd "$(dirname "$0")" && d=$(mktemp -d) && python3 check.py "$d" > run.out && cat run.out; rm -rf "$d"
