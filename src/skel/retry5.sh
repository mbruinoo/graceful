# retry5.sh TL SKELETON : go on from the lines already derived for a skeleton with 5 inner nodes
O=src/skel/out; cp "$O/up5/$2.txt" "$O/up5/$2.init"; INIT="$O/up5/$2.init" EDGE=1 WALK=1 SELF=1 KEEP=${KEEP:-40} TAG="_r$2" POOL=$O/pool4d.txt OMP_NUM_THREADS=1 python3 src/skel/aim.py 4 3 3 5 $1 "$2" > "$O/up5/$2.log2" 2>&1; mv "$O/aim4_3_3_1111_r$2.txt" "$O/up5/$2.txt"
