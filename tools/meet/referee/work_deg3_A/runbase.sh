#!/bin/sh
# runbase.sh DIR JOB... : base sizes; JOB = n (one size), n:g (one size, 55 groups of pairs), lo-hi (all sizes lo..hi in one reading)
# needs in DIR: b15 (blocksA), cb cc (certA), T24 (tabA) and the programs baseA, seekA, exactA
D=$1; shift; # R: rounds of the block search before the complete search
 for j in "$@"; do export GRP=0 HI=74; case $j in *:g) n=${j%:g}; GRP=1; a=$n;; *-*) n=$j; a=-${j%-*}; HI=${j#*-}; GRP=1;; *) n=$j; a=$j;; esac
 [ -e $D/r$n ] || { $D/baseA $a 28 $D/l$n B:$D/b15 B:$D/cb C:$D/cc T:$D/T24 > $D/r$n.t && mv $D/r$n.t $D/r$n; }
 R=1; [ ${n%%[:-]*} -le 30 ] && R=0
 [ -e $D/e$n ] || { $D/seekA $R 9999 $D/T24 < $D/l$n > $D/s$n 2> $D/e$n.t && mv $D/e$n.t $D/e$n; }
 [ -e $D/ex$n ] || { $D/exactA 60000000 4 < $D/s$n > $D/x$n 2> $D/ex$n.t && mv $D/ex$n.t $D/ex$n; }
 echo "$n: $(cat $D/r$n) | $(cat $D/e$n) | $(tr '\n' ' ' < $D/ex$n)" >> $D/log
done
