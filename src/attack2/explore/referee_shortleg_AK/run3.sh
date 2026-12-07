for N in $(seq 6 28); do
  yes=""; no=""
  for b in $(seq 2 $N); do for c in $(seq $b $N); do
    a=2; [ $((a+b+c)) -ne $N ] && continue
    [ $b -lt 2 ] && continue
    r=$(./ex 1 2000000000 2 $b $c 2>/dev/null)
    case $r in BLOCK) yes="$yes (2,$b,$c)";; NONE) no="$no (2,$b,$c)";; *) echo "TIMEOUT $N $b $c";; esac
  done; done
  echo "N=$N BLOCK:$yes"; echo "N=$N NONE:$no"
done
