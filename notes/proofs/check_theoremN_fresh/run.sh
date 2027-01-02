#!/bin/sh
# Fresh reader, Theorem N: under two minutes, one thread, standard library only.
cd "$(dirname "$0")" || exit 1
python3 -B fresh.py
