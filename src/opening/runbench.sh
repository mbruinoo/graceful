#!/bin/bash
# runbench.sh: the step-4 benchmark (baselines rerun with the same binary, then rule M whole-chain and first-20-dots)
cd "$(dirname "$0")"
./bench.sh N50_jump        N 50  20 "--method jump"
./bench.sh N50_jump_M      N 50  20 "--method jump --rule opening=1000:maxend"
./bench.sh A100_dfs        A 100 30 ""
./bench.sh A100_dfs_M      A 100 30 "--rule opening=1000:maxend"
./bench.sh N100_jump       N 100 30 "--method jump"
./bench.sh N100_jump_M     N 100 30 "--method jump --rule opening=1000:maxend"
./bench.sh A50_dfs         A 50  20 ""
./bench.sh A50_dfs_M       A 50  20 "--rule opening=1000:maxend"
./bench.sh A100_dfs_M20    A 100 30 "--rule opening=20:maxend"
./bench.sh N50_jump_M20    N 50  20 "--method jump --rule opening=20:maxend"
