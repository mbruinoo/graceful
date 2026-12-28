# sh loop.sh DIR ALPHABET : add rows until every word over ALPHABET is accepted.  DIR must hold rows.txt (see run.sh);
# new rows go to DIR/add*.rows.  Each round: run the automaton; for each refused word ask for a block on its shortest
# suffix that will do, and for what is left ask for a labelling of the whole tree (from either end).
set -e
D=$1; A=$2; here=$(cd "$(dirname "$0")" && pwd); (cd "$here/../moves" && python3 gen.py)
for p in auto fix whole starts; do g++ -O3 -march=native -pthread -std=c++17 -o "$D/$p" "$here/$p.cpp"; done
g++ -O3 -march=native -pthread -std=c++17 -o "$D/ask" "$here/../bare/ask.cpp"; rm "$here/../moves/se128.h"; cd "$D"
for r in $(seq 1 20); do
  CAP=8000000 REF=ref.txt ./auto 400 $A rows.txt $(ls add*.rows 2>/dev/null) > run.txt; tail -1 run.txt
  [ -s ref.txt ] || break
  : > new.rows; cp ref.txt todo.txt
  for k in $(seq 3 24); do ASK=$k ./fix todo.txt rows.txt $(ls add*.rows 2>/dev/null) new.rows > ask.txt 2>/dev/null; [ -s still.txt ] || break
    cp still.txt todo.txt; grep -v ' T$' ask.txt > a2.txt || true; TRIES=60 ./ask < a2.txt >> new.rows 2>/dev/null; done
  ./fix todo.txt rows.txt $(ls add*.rows 2>/dev/null) new.rows > /dev/null 2>&1
  TRIES=3000 timeout 600 ./whole < still.txt > w.rows 2> w.err || true
  grep -v '^none' w.err | awk '{print $2}' > hard.txt || true
  python3 -I -c "
for w in open('hard.txt').read().split(): print(w[:-1][::-1]+'e')" > hr.txt
  TRIES=3000 timeout 600 ./whole < hr.txt > w2.rows 2> w2.err || true; python3 -I "$here/flip.py" < w2.rows > w2f.rows
  awk '{print $3}' w2f.rows > got.txt; grep -vxFf got.txt hard.txt > h2.txt || true; TRIES=100000 timeout 600 ./whole < h2.txt > w4.rows 2> w4.err || true
  grep '^none' w.err || true                       # a tree with no alpha-labelling at all: look at it
  cat new.rows w.rows w2f.rows w4.rows > add_${A}_$r.rows
done
