#!/bin/sh
# tables/sink.txt: one loose core (rule lfg), random trees, with and without a sink on number 0. ~30 min on 4 cores.
#  base: no sink.  zero: the node with most reserve leaves on 0.  plant: half the reserve at one node, placed by the
#  rule.  plantzero: the same tree, that node on 0.  designed: and the core leaves that many values unused as numbers
#  and as lengths, for the node's leaves.  natdesigned: the same design on the unplanted tree.
cd "$(dirname "$0")"; [ -n "$1" ] || : > tables/sink.txt
run(){ v=$1
  for c in "60 13 1" "60 15 1" "120 21 1" "120 25 1" "250 30 2" "250 36 2" "500 48 4" "500 57 4"; do set -- $c; h=$(($2/2))
    case $v in base) e="";; zero) e="SINK=1";; plant) e="PLANTN=$h";; plantzero) e="PLANTN=$h SINK=1";; designed) e="PLANTN=$h SINKD=1";; natdesigned) e="SINKD=1";; esac
    echo "$v $1 $2 $(env $e PER=$3 timeout 1500 ./reserve leaf random $1 $2 lfg 100 1 3 $(($3*200)) | cut -d' ' -f6-)" >> tables/sink.txt
  done; }
for v in ${1:-base zero plant plantzero designed natdesigned}; do run $v & done; wait
