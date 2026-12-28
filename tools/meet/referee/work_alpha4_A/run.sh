# sh run.sh DIR : referee A's checks of src/lobster/ALPHA4.md.  Needs g++, python3, python-sat; about 1 hour, 6 GB.
# (small.cpp is walk.cpp's row reader and step, followed by an exhaustive pass over all words to 27 nodes.)
set -e
D=$1; mkdir -p "$D"; here=$(cd "$(dirname "$0")" && pwd); cp "$here"/*.py "$here"/*.cpp "$D"
[ -f "$D/rows.txt" ] || { python3 "$here/../../../scratch/scratch.py" get deg4/alpha4_frozen_rows_28dec.txt.xz "$D/rows.xz"; xz -dc "$D/rows.xz" > "$D/rows.txt"; }
export ALPHA4_EXC="$here/../../../../src/lobster/deg4/exceptions.txt"
cd "$D"
python3 chk.py                                   # every row from the definition; writes rows012.txt
g++ -O3 -march=native -std=c++17 -o walk walk.cpp; g++ -O3 -march=native -std=c++17 -o small small.cpp
./walk rows012.txt abcde 14 30000000             # closed=1, refused 0
./walk rows012.txt 012abcde 14 60000000          # closed=1, refused 0
./small rows012.txt 012abcde 30 > missed27.txt   # every word to 27 nodes; 67 missed
python3 words.py 20; python3 m27.py; python3 joins.py; python3 p5.py; python3 build.py 2 1000
