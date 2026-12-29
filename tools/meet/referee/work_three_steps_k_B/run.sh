#!/bin/sh
# Reader B's check of the eleven-letter theorem. One command: sh tools/meet/referee/work_three_steps_k_B/run.sh
set -e
D=$(cd "$(dirname "$0")" && pwd); R=$D/../../../..; T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
g++ -O3 -march=native -std=c++17 -o "$T/walk" "$D/walk.cpp"
g++ -O3 -march=native -std=c++17 -pthread -o "$T/small" "$D/small.cpp"
xz -dc "$R/src/cubic3/k/rows11.txt.xz" > "$T/rows11.txt"
sha256sum < "$T/rows11.txt"
"$T/walk" "$T/rows11.txt"          # rows, Machine Lemma A, 1000 whole trees
"$T/walk" "$T/rows11.txt" -nok     # control: without the k rows the walk must refuse
"$T/small" 22                      # Machine Lemma B
