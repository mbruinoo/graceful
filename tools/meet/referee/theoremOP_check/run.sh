#!/bin/sh
# Referee A's checks of notes/zero_one_pile.md. About 6 minutes, one thread.
set -e
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
T=$(mktemp -d); trap 'rm -r "$T"' EXIT
echo "== builder: Theorem 1 on all trees with at most 11 nodes off the pile (p counted), N mod 4"; python3 build.py t1 11
echo "== builder: random trees, Theorem 1 (v next to p) and Theorem 2 (distance 2 to 7)"; python3 build.py rand1 1500 11; python3 build.py rand2 1500 5
echo "== exact search: F = pile sizes b with no labelling, ? = not decided at the node cap"
g++ -O2 -o "$T/exact" exact.cpp
cat > "$T/sum.py" <<'PY'
import sys
D=other=und=0; zero=[]
for line in open(sys.argv[1]):
    h,F,U=line.split('|'); a=list(map(int,h.split())); s,v=a[0],a[1]; par=[None]+a[2:]
    adj=[[] for _ in range(s)]
    for i in range(1,s): adj[i].append(par[i]); adj[par[i]].append(i)
    F=[int(t) for t in F.split()[1:]]; und+=bool(U.split()[1:])
    two_stars=par[v]==0 and len(adj[v])==2 and all(len(adj[y])==1 for w in adj[v] for y in adj[w] if y!=v)
    if two_stars: D+=1
    elif any(b>0 for b in F): other+=1; print("  unexpected:",line.strip())
    elif F: zero.append(h.strip())
print("  two-star cases",D,"; other cases failing at some b>0:",other,"; failing only at b=0:",zero,"; cases with an undecided b:",und)
PY
# leaves at p are part of the pile, so rests have none
python3 gen.py 3 9 > "$T/c"; echo " rests with 3 to 9 nodes, b = 0..5"; "$T/exact" 0 5 < "$T/c" > "$T/r"; python3 "$T/sum.py" "$T/r"
python3 gen.py 3 8 > "$T/c"; echo " rests with 3 to 8 nodes, b = 6..30"; "$T/exact" 6 30 < "$T/c" > "$T/r"; python3 "$T/sum.py" "$T/r"
python3 gen.py 9 9 > "$T/c"; echo " rests with 9 nodes, b = 6..26"; "$T/exact" 6 26 < "$T/c" > "$T/r"; python3 "$T/sum.py" "$T/r"
