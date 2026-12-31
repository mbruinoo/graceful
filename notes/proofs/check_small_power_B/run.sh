#!/bin/sh
# KIND SEED SIZE cuts M L V-list [control]; about 15 s with 4 processes
export OPENBLAS_NUM_THREADS=1
{ printf '%s\n' "star 1 5000 20 20 20" "path 1 300000 1500-12 20 20" "path 1 600000 1500-25 20 20" "path 1 1200000 1500-50 20 20" "path 1 600000 1500-20-4 60 20" "random 1 200000 3000 60 60" "random 2 200000 3000 60 60" \
 "comb 1 60000 3000-6 250 80" "comb 3 60000 3000-6 300 80" "deep 1 300000 4000-6 300 200" "deep 3 300000 4000-6 400 200" "spider 1 6000 4000-8 250 100" "spider 2 6000 4000-8 250 100" "deep 2 400000 4000-8-3 300 200 lin" "random 1 300000 4000-6 450 200" \
 "path 1 300000 1500-12 20 20 full flip" "deep 1 300000 4000-6 300 200 full flip" "comb 1 60000 3000-6 250 80 full flip" "comb 1 60000 3000-6 250 80 full half" "deep 1 300000 4000-6 300 200 full half" "spider 1 6000 4000-8 250 100 full half"
} | xargs -P4 -I{} sh -c 'python3 sets.py {} 2>&1 | tail -1' | sort > run.out
cat run.out
