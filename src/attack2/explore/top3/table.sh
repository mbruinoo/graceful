for m in 1 2 3 4 5 6; do
 K=$((3*m+12)); line="m=$m:"
 for k in $(seq 1 $K); do r=$(ZLIMIT=${ZL:-300000000} timeout 300 ./tb3 $m $k 2>/dev/null | head -1); line="$line $k:${r:-timeout}"; done
 echo "$line"
done
