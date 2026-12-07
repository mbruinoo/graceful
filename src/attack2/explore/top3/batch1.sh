for m in 4 5 6; do for e in 2 3 4 5; do k=$((2*m+1+e)); echo "### m=$m k=$k"; timeout 200 python3 pieces.py $m $k --time 150; done; done
