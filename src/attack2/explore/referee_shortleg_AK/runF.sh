for m in 1 2 3; do
  twos=""; for i in $(seq 1 $((2*m))); do twos="$twos 2"; done
  line=""
  for b in $(seq 2 2 30); do
    r=$(timeout 600 ./ex $m 400000000 $twos $b 2>/dev/null)
    line="$line $b:$r"
  done
  echo "m=$m $line"
done
