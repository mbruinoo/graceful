#!/bin/sh
# base.sh BIN DIR N0 N1: lists and labels, size by size, what one cut leaves (types in DIR/types, tables DIR/P, guaranteed places DIR/G). Lists are deleted once settled.
B=$1; D=$2
for n in $(seq $3 $4); do grep -q "^TYPE $n " $D/types || continue
  $B/list $D/P $D/G $D/types $n $n 100000000000 > $D/L$n || exit 1; grep '^n ' $D/L$n; $B/settle $D/L$n || exit 1; [ -n "$KEEP" ] || rm -f $D/L$n; done
echo "base $3 to $4 done"
