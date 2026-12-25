# sizescan.sh SLOPE N TOP: one line per range of t (3 percent wide) from the t where the count of inner_25dec.md section 7 stops (N/15.5) to TOP, n >= N
mu=$1; N=$2; t=$((N*10/155)); while [ $t -lt $3 ]; do u=$((t*103/100+1)); printf '%s %s %s %s\n' $mu $t $u $N; t=$u; done
