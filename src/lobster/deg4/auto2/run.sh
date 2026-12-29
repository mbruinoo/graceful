# sh run.sh DIR : the numbers of ../../ALPHA4_2.md for the letter set 0123abcde from the stored rows: every new row from the
# definition, the walk, the second program (../auto/indep.cpp, unchanged) and 2,500 built trees.  About 1.5 hours, 4 cores.
# To find rows again instead: cp DIR/rows.txt and an empty g file, then  python3 -I grow.py DIR 0123abcde 40  (not the same rows).
set -e
D=$1; mkdir -p "$D"; here=$(cd "$(dirname "$0")" && pwd); S="$here/../../../../tools/scratch/scratch.py"
[ -f "$D/rows.txt" ] || { python3 "$S" get deg4/alpha4_frozen_rows_28dec.txt.xz "$D/rows.xz"; xz -dc "$D/rows.xz" > "$D/rows.txt"; }
[ -f "$D/new.rows" ] || { python3 "$S" get deg4/auto2_rows_28dec.txt.xz "$D/new.xz"; xz -dc "$D/new.xz" > "$D/new.rows"; }
sh "$here/build.sh" "$D"
g++ -O3 -march=native -std=c++17 -o "$D/indep" "$here/../auto/indep.cpp"
cd "$D"
python3 -I "$here/../check_rows.py" new.rows | tail -1
./walk 0123abcde rows.txt new.rows
./indep 0123abcde rows.txt new.rows
cat rows.txt new.rows > all.txt
python3 -I "$here/../auto/trees.py" all.txt 0123abcde 2000 500
