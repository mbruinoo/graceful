#!/bin/bash
# bench.sh SIZES: run par on bench/ ; results in out/b_FAMILY_SIZE.res, certificates in out/b_FAMILY_SIZE.txt
export WPB=0.5 WPS=0.3 MOB=0.5 NE=15
for n in $@; do case $n in 17|20) c=10; W=20;; 30|33) c=30; W=20;; 50|65) c=60; W=20;; 100) c=60; W=50;; esac; export W
  for f in bench/*_$n.txt; do b=$(basename $f .txt); rm -f out/b_$b.txt; OUTF=out/b_$b.txt ./par $c < $f > out/b_$b.res; done; done
