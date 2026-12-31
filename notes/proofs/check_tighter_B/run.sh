#!/bin/sh
# reader B's check of tighter_B_31dec.md; standard library only, one thread
cd "$(dirname "$0")" && set -e
{ for m in small big controls numbers; do echo "== $m"; python3 check.py $m; done; } | tee check.out
