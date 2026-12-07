#!/bin/bash
for k in $(seq $3 $4); do for b in $(seq $1 $2); do
  legs="$b"; for i in $(seq 1 $k); do legs="$legs 2"; done
  echo "$b $k $(./deal 200000000 $legs)"
done; done
