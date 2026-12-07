# for each m, list (k,T) with a zigzag split block, in order of k+2T
for m in 1 2 3 4; do
 for W in $(seq $((4*m+2)) $((14*m+10))); do
  for k in $(seq $((2*m+1)) $W); do
   T2=$((W-k)); [ $((T2%2)) -ne 0 ] && continue; T=$((T2/2))
   lo=$((m + (2*k+2)/3)); [ $T -lt $lo ] && continue; [ $T -ge $((m+3*k)) ] && continue
   r=$(timeout 80 python3 splitsearch.py $m $k $T 2>/dev/null | head -1)
   echo "m=$m k=$k T=$T k+2T=$W $r"
   [ "$r" = SAT ] && found=1
  done
  [ "$found" = 1 ] && { found=0; break; }
 done
done
