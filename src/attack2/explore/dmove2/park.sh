#!/bin/bash
# par.sh CAP IN OUT [ENV...] : run dfind on IN split 4 ways (round robin), output sorted back to input order
CAP=$1; IN=$2; OUT=$3; shift 3
D=$(mktemp -d); awk -v d="$D" '{print NR" "$0 > d"/p"(NR%4)}' "$IN"
for k in 0 1 2 3; do [ -f $D/p$k ] && (cut -d' ' -f2- $D/p$k | env "$@" ./dfindk "$CAP" > $D/o$k 2>$D/e$k) & done; wait
for k in 0 1 2 3; do [ -f $D/p$k ] && paste -d' ' <(cut -d' ' -f1 $D/p$k) $D/o$k; done | sort -n | cut -d' ' -f2- > "$OUT"
cat $D/e* >&2; rm -rf "$D"
