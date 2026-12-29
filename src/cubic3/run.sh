# sh run.sh DIR : the numbers of THREE_STEPS.md §4 from the stored rows.  About 15 minutes on 4 cores, 8 GB.  SCRATCH_URL set.
set -e
D=$1; mkdir -p "$D"; here=$(cd "$(dirname "$0")" && pwd); A=eabcdfghij
[ -f "$D/J.rows" ] || { python3 "$here/../../tools/scratch/scratch.py" get cubic3/three_steps_rows_29dec.txt.xz "$D/J.xz"; xz -dc "$D/J.xz" > "$D/J.rows"; }
for p in small walk indep; do g++ -O3 -march=native -pthread -std=c++17 -o "$D/$p" "$here/$p.cpp"; done
cd "$D"
./small 22                                                # every tree of at most 22 nodes, complete search
python3 -I "$here/check.py" rows J.rows | tail -1         # every row from the definition
Q0=16 ./walk $A J.rows                                    # every word
./indep $A J.rows                                         # every word, second program
python3 -I "$here/check.py" build 1000 1000 $A J.rows     # 1,000 whole trees built from the rows and tested
python3 -I "$here/check.py" small 22 $A J.rows            # small trees by the second route
python3 -I "$here/parity.py" 18
