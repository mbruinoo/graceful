#!/bin/bash
# (b, 2^k) spiders: valid deal or not, b=3..B, k=0..K
B=${1:-60}; K=${2:-8}
for k in $(seq 0 $K); do for b in $(seq 3 $B); do
  legs="$b"; for i in $(seq 1 $k); do legs="$legs 2"; done
  r=$(./deal 2000000000 $legs)
  echo "$b $k $r"
done; done
