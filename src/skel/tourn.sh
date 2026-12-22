# tourn.sh S POOL LIST TL : switch the kinds of steps on and off; one row per rule set: which skeletons with S+1 inner nodes are settled for all leaf numbers from the pool below
O=src/skel/out; export KEEP=12 OMP_NUM_THREADS=1 POOL=$2
r(){ TAG="_t$1" timeout 300 python3 src/skel/aim.py $S $K $J 8 $TL $k 2>&1 | grep -o 'all leaf numbers [0-9]*' | awk -v n="$1" -v k="$k" '{print n, k, $4}'; }
S=$1; TL=$4
for k in $(cat $3); do
 K=3 J=1 BIRTH=1 EDGE=0 WALK=0 SELF=0 r one_leaf
 K=3 J=3 BIRTH=1 EDGE=0 WALK=0 SELF=0 r star123
 K=3 J=4 BIRTH=0 EDGE=1 WALK=0 SELF=0 r edge_only
 K=3 J=1 BIRTH=1 EDGE=0 WALK=1 SELF=1 r one_leaf+grow
 K=3 J=3 BIRTH=1 EDGE=0 WALK=1 SELF=1 r star123+grow
 K=3 J=1 BIRTH=0 EDGE=1 WALK=1 SELF=1 r edge+grow
 K=0 J=3 BIRTH=1 EDGE=0 WALK=0 SELF=1 r all_K0
 K=1 J=3 BIRTH=1 EDGE=1 WALK=0 SELF=1 r all_K1
 K=2 J=3 BIRTH=1 EDGE=1 WALK=0 SELF=1 r all_K2
done
