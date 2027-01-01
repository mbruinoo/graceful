#!/bin/sh
# Reader B, midpoint rule. One thread, no build, under a minute.
cd "$(dirname "$0")" || exit 1
exec python3 -B check.py
