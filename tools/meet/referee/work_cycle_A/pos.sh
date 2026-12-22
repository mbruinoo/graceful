#!/bin/sh
# least possible longest cycle for the path on n nodes with v at distance a from an end.  usage: pos.sh spiderbinary n a secs
b=$(($2-1-$3)); [ $3 -gt 0 ] && l="$3 $b" || l=$b
for k in 2 3 4 5 6 7; do r=$($1 $k $4 0 $l); case "$r" in *YES*) echo "$2 $3 $k"; exit;; *TIMEOUT*) echo "$2 $3 >=$k?"; exit;; esac; done; echo "$2 $3 >7"
