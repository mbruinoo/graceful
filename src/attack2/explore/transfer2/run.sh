#!/bin/sh
# Rebuild all outputs of transfer2/ (EXPECTED.txt T1-T4).
set -e
cd "$(dirname "$0")"
for nv in 50 100 200; do python3 inv.py 30 $nv 1 sub; done > inv.out
python3 inv.py 200 100 7 sub >> inv.out; python3 inv.py 100 200 8 >> inv.out
python3 rule.py 20 100 3 > rule.out
python3 key.py 40 100 5 > key.out
for nv in 50 100 200; do python3 order.py 40 $nv 11; done > order.out
python3 order.py 200 500 12 >> order.out; python3 order.py 100 1000 13 >> order.out; python3 order.py 20 3000 14 >> order.out
python3 order.py 40 100 11 rev > order_rev.out; python3 order.py 20 500 12 rev >> order_rev.out   # negative control
