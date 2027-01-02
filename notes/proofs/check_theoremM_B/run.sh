#!/bin/sh
# Theorem M, reader B: about 15 minutes in all, one thread, no packages
cd "$(dirname "$0")" || exit 1
python3 -B lemma.py             # the free-shift lemma
python3 -B tables.py            # the starts as printed on the page
python3 -B starts_hand.py 7     # the case list by hand, tested on real trees (2 minutes)
python3 -B route_c.py           # route C: free shift and prepaid places together (4 minutes)
python3 -B route_b.py 40        # route B: start, spare, prepaid places, jumps (7 minutes)
