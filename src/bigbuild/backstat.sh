#!/bin/bash
# backstat.sh: how far do annealed graceful lines of whole trees peel back (class A, every legal one- and two-leaf peel,
# depth-first with a memo, 20,000 nodes per line)? 10 random trees at 20 and at 30 dots, 5 s per tree.
cd "$(dirname "$0")"
for N in 20 30; do
  python3 gen.py random $N 10 77 | BACKSTAT=1 ./bigbuild A --method back --cap 5 2>&1 >/dev/null | grep backline |
  awk -v n=$N '{c++; r=$5; if (r==n) z++; if (r==2) full++; s+=n-r} END{printf "%d dots: %d annealed lines; peeled to one edge %d; not a single peel %d (%.0f%%); mean leaves peeled %.1f\n", n, c, full, z, 100*z/c, s/c}'
done
