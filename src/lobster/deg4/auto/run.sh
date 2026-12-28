# sh run.sh DIR : the numbers of ../../ALPHA4.md from the stored rows, both programs, four letter sets, and 2,500 built
# trees each.  About 2 hours on 4 cores, 8 GB.
set -e
D=$1; mkdir -p "$D"; here=$(cd "$(dirname "$0")" && pwd); S="$here/../../../../tools/scratch/scratch.py"
[ -f "$D/rows.txt" ] || { python3 "$S" get deg4/alpha4_frozen_rows_28dec.txt.xz "$D/rows.xz"; xz -dc "$D/rows.xz" > "$D/rows.txt"; }
g++ -O3 -march=native -pthread -std=c++17 -o "$D/auto" "$here/auto.cpp"
g++ -O3 -march=native -std=c++17 -o "$D/indep" "$here/indep.cpp"
cd "$D"
python3 -I "$here/../check_rows.py" rows.txt | tail -1            # every row from the definition
for A in abcde 0abcde 01abcde 012abcde; do
  CAP=8000000 ./auto 400 $A rows.txt | tail -1
  ./indep $A rows.txt
  python3 -I "$here/trees.py" rows.txt $A 2000 500
done
