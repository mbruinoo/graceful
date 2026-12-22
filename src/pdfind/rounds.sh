#!/bin/bash
# rounds.sh FILE SEC1 SEC2 ..: beam on FILE, then again on what is still open, with more time each round.  Results in FILE.r (last verdict per tree)
f=$1;shift;grep -v '^$' $f | cut -d' ' -f1 | sort -u > $f.todo;: > $f.r;s=1
for t in "$@"; do ./beam $t $s < $f.todo > $f.o; grep FOUND $f.o >> $f.r; grep OPEN $f.o > $f.open; cut -d' ' -f1 $f.open > $f.todo; echo "$f round $t s: found $(grep -c FOUND $f.o) open $(wc -l < $f.todo)"; s=$((s+1)); [ -s $f.todo ] || break; done
cat $f.open >> $f.r; rm -f $f.o $f.todo
