#!/bin/sh
# Rebuild every output in arms/ (python3 only).  Run from this directory.
set -e
python3 thmD_W.py > thmD_W.out                      # Theorem D builds: arm leaves removable at the end (only 1)
python3 wcheck.py > wcheck.out                      # all labellings, k <= 4: at most 2 arm leaves removable at once (~5 min)
for k in 3 4 5 6 7; do python3 bandsearch.py 1 2 $k - no 2; done | python3 showband.py > bandsearch.out
python3 bandsearch.py 1 2 5 2 no 100 | python3 showband.py > band_k5_all.out   # where the recipe was read off (7th line)
python3 recipe.py twocopies 2 3 21 2 > twocopies.out; python3 recipe.py twocopies 3 3 21 2 >> twocopies.out
python3 recipe.py twocopies 4 3 21 2 >> twocopies.out
for s in 2 3; do for k in 51 101; do python3 recipe.py twocopies $s $k $k; done; done >> twocopies.out
# sweep: beta <= 4, s <= 6, k <= 60, and k = 100 (beta <= 2, s <= 3); several minutes
args=""; for b in 1 2 3 4; do for s in 1 2 3 4 5 6; do for k in $(seq 1 60); do args="$args $b,$s,$k"; done; done; done
for b in 1 2; do for s in 1 2 3; do args="$args $b,$s,100"; done; done
python3 rungeneral.py $args > sweep.out
