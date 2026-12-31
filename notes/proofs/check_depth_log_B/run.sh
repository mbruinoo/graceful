#!/bin/sh
# KIND SEED SIZE M L [control]; about 25 s with 4 processes
export OPENBLAS_NUM_THREADS=1
{ printf '%s\n' "d2 1 300 20 8" "d3even 1 3000 20 8" "d3 1 3000 100 60" "d3 3 3000 100 60" "d3 4 6000 100 60" "d3wild 1 3000 150 60" "d3wild 2 3000 200 30" "d3wild 3 1500 80 100" "d3wild 4 1500 80 60" \
  "d4 2 12000 300 100" "d4 3 12000 300 100" "d4 4 12000 300 100" "d4 5 12000 300 100" "d3wild 1 3000 150 60 half" "d3wild 1 3000 150 60 noclock" "d3wild 3 1500 80 100 half" "d3wild 3 1500 80 100 noclock" "two 5 12000 60 20" "two 6 12000 60 20" "two 7 8000 80 25" "two 5 12000 60 20 half" "two 5 12000 60 20 noclock" "two 7 6000 80 20"
} | xargs -P4 -I{} sh -c 'python3 whole.py {} 2>&1 | tail -1' | sort > run.out
cat run.out
