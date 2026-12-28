# sh run.sh DIR : every number of ../../RESETS4.md, about 10 min on 4 cores.  DIR is an empty scratch directory.
set -e
D=$1; mkdir -p "$D"; here=$(cd "$(dirname "$0")" && pwd); cd "$here"
[ -f "$D/rows.txt" ] || { python3 ../../../../tools/scratch/scratch.py get deg4/alpha_rows_27dec.txt.xz "$D/rows.xz"; xz -dc "$D/rows.xz" > "$D/rows.txt"; }
g++ -O3 -march=native -pthread -o "$D/blocks" ../blocks.cpp
g++ -O3 -march=native -pthread -o "$D/reset" reset.cpp
g++ -O3 -march=native -o "$D/stuck" stuck.cpp
cp loop.sh kinds.py tails.py ../check_rows.py "$D/"; cd "$D"
echo "== 1. resets among all stretches of 1 to 5 letters (rows of the table only)"; ./reset 5 R.bin rows.txt
echo "== 2. words with no first stretch from place 0 to a place in 0..5"; : > more.txt; FROM=4 bash loop.sh 0 012345 10 rows.txt more.txt
echo "== 3. the listed kinds"; python3 -I kinds.py .
echo "== 4. place 0 alone"; python3 -I tails.py .
echo "== new rows, tested from the definition"; cat more.txt kinds.rows tails.rows > new.rows; python3 -I check_rows.py new.rows
