# rise.sh S POOL TL SKELETON : one skeleton with S+1 inner nodes from the pool below; log and lines to out/up<S+1>/
O=src/skel/out; [ -s "$O/up$(($1+1))/$4.txt" ] && exit 0; n=$(($1+1)); EDGE=1 WALK=1 SELF=1 KEEP=12 TAG="_$4" POOL=$2 OMP_NUM_THREADS=1 python3 src/skel/aim.py $1 3 3 ${BOX:-8} $3 "$4" > "$O/up$n/$4.log" 2>&1; mv "$O/aim$1_3_3_1111_$4.txt" "$O/up$n/$4.txt"
