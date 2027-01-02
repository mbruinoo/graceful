#!/bin/sh
# Repair of Theorem M (notes/zero_middle_repair.md): about 3 minutes, one thread, no packages.
cd "$(dirname "$0")" || exit 1
python3 -I free_shift.py                       # route C: the free shift on real trees
for m in A B2 B3; do python3 -I parity_second.py $m 2>/dev/null; done   # Lemma S with parity, complete
echo 'control, at most 3 places: some shapes must fail'
python3 -I parity_second.py A --hmax=3 2>/dev/null | cut -c1-200 | head -3
