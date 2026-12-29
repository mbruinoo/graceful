#!/bin/sh
# Reader B's check of the nine letters 0123abcde, from the repository alone. Usage: sh run.sh   (about 15 minutes, 1 core, about 4 GB)
set -e
S=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
xz -dc "$S/../../../../src/lobster/deg4/auto3/rows_0123abcde.txt.xz" > "$W/rows.txt"; sha256sum < "$W/rows.txt"
g++ -O3 -march=native -std=c++17 -o "$W/walk" "$S/walk.cpp"; g++ -O3 -march=native -std=c++17 -o "$W/small" "$S/small.cpp"
cp "$S/words.py" "$S/controls.sh" "$W"; cd "$W"
./walk rows.txt rows
./walk rows.txt walk            # Lemma A
./walk rows.txt short           # Lemma B (i)
./small missed27.txt            # Lemma B (ii)-(iv)
diff exceptions.txt "$S/exceptions.txt" && echo "exceptions as committed"
./walk rows.txt whole 1000 1
python3 -I words.py 17 20       # the class against the words; the parity lemma
echo "controls (refusals expected)"; sh controls.sh
