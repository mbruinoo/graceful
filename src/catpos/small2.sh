#!/bin/sh
# Surplus 2, sizes $1 to $2: every place of every node, by search alone.  Reader B's places.cpp and wide.h (notes/proofs/check_wide), the only change being "best<=1" -> "best<=2" in inclass().
S=../../notes/proofs/check_wide; D=out/b2; mkdir -p $D
sed 's/if(best<=1)return true;/if(best<=2)return true;/' $S/wide.h > $D/wide.h; cmp -s $S/wide.h $D/wide.h && { echo "class not changed"; exit 1; }
# 65 nodes have 64 sums: the mask of all sums, (1<<64)-1, needs all 64 bits (the shift alone gives 0).  Nothing changes below 65.
sed -i 's/(1ull<<(t.n-1))-1/(~0ull>>(65-t.n))/g' $D/wide.h; [ $(grep -c '~0ull>>(65-t.n)' $D/wide.h) = 2 ] || { echo "mask not changed"; exit 1; }
cp $S/places.cpp $D/; g++ -O3 -march=native -std=c++17 -fopenmp -o $D/places $D/places.cpp || exit 1
cp $S/base.cpp $D/; g++ -O3 -march=native -std=c++17 -fopenmp -o $D/base $D/base.cpp || exit 1  # every wish, by search alone: used by wide2_tail.sh for the pairs still open
for n in $(seq $1 $2); do $D/places $n; done
