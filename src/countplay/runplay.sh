# the table: sh runplay.sh outdir   (8 players x 6 sizes x 40 random + 40 awkward, with and without 100 placements)
out=$1; mkdir -p $out
for n in 14 18 25 40 60 100; do for p in blind crude big short2 linear model model_repair crude_orders; do echo "$p $n"; done; done |
  BACK=1 OMP_NUM_THREADS=1 xargs -P 4 -n 2 sh -c 'python3 play_count.py $0 40 $1 > '"$out"'/$0_$1.json'
