#!/usr/bin/env python3
"""Mine a table of exact leaf repairs (output of leafsweep.py) for regularities.
  python3 leafmine.py FILE     FILE = lines printed by leafsweep.py (the trees and lines are rebuilt from the seeds)
"""
import sys, re, os, random, subprocess
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
def run(prog, args, inp): return subprocess.run([os.path.join(here, prog)] + args, input=inp, capture_output=True, text=True).stdout.strip().split("\n")
cache = {}
def setup(N, seed):
    if (N, seed) in cache: return cache[N, seed]
    r = random.Random(seed * 100003 + N); E = [(r.randrange(i), i) for i in range(1, N)]; s = list(range(N)); r.shuffle(s)
    line = None
    for t in range(6):
        o = run("leafnear", [str(4000000 * (t + 1) * max(1, N // 40)), "4", str(seed + t)], "%d\n" % N + "".join("%d %d\n" % e for e in E) + " ".join(map(str, s)) + "\n")
        if o[0] != "none": line = [int(x) for x in o[1].split()]; break
    cache[N, seed] = (E, line); return E, line
C = Counter(); games = 0; sizes = Counter(); cyc = Counter(); frac = []
for l in open(sys.argv[1]):
    m = re.match(r"N=(\d+) seed (\d+) leaf on (\d+) .*?: (\d+)  moved dots:(.*?)(\[|$)", l)
    if not m or m.group(4) == "0": continue
    N, seed, v, k = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))
    mv = {int(d): (int(a), int(b)) for d, a, b in re.findall(r"(\d+)\((\d+)->(\d+)\)", m.group(5))}
    E, line = setup(N, seed); E2 = E + [(v, N)]; s0 = line + [N]; s1 = list(s0)
    for d, (a, b) in mv.items(): assert s0[d] == a; s1[d] = b
    assert len({abs(s1[a] - s1[b]) for a, b in E2}) == N
    deg = Counter(); [deg.update(e) for e in E2]; adj = {d: set() for d in range(N + 1)}
    for a, b in E2: adj[a].add(b); adj[b].add(a)
    games += 1; sizes[k] += 1
    leaf, par = N, v; zero0 = s0.index(0); zero1 = s1.index(0); end1 = s1.index(N)
    C["leaf itself moves"] += leaf in mv
    C["leaf's parent moves"] += par in mv
    C["dot on slot 0 stays put"] += zero0 not in mv
    C["dot on the old far wall (slot N-1) stays put"] += s0.index(N - 1) not in mv
    C["the dot sent to the new end slot is a leaf of the tree"] += deg[end1] == 1
    C["the dot sent to the new end slot was a neighbour of the slot-0 dot all along"] += end1 in adj[zero0] and zero0 not in mv
    C["new leaf lands on the slot the end-dot vacated"] += leaf in mv and mv[leaf][1] == s0[end1]
    lv = sum(deg[d] == 1 for d in mv); C["moved dots that are leaves of the tree"] += lv; C["moved dots in all"] += k
    C["tree leaves among all dots (for comparison)"] += sum(deg[d] == 1 for d in range(N + 1)); C["all dots"] += N + 1
    C["moved dots all tree-leaves"] += lv == k
    # brackets whose number changes
    ch = sum(abs(s0[a] - s0[b]) != abs(s1[a] - s1[b]) for a, b in E2); C["brackets whose number changes"] += ch
    # cycles
    to = {a: b for a, b in mv.values()}; seen = set(); lens = []
    for a in to:
        if a in seen: continue
        n = 0; x = a
        while x not in seen: seen.add(x); x = to[x]; n += 1
        lens.append(n)
    cyc[tuple(sorted(lens))] += 1
    # are the moved dots connected in the tree (as a set, via tree edges)?
    S = set(mv); comp = 0; left = set(S)
    while left:
        comp += 1; st = [left.pop()]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y in left: left.remove(y); st.append(y)
    C["moved dots form one connected piece of the tree"] += comp == 1; C["pieces"] += comp
print("games with a real repair:", games, " sizes:", dict(sorted(sizes.items())))
for k in ["leaf itself moves", "leaf's parent moves", "dot on slot 0 stays put", "dot on the old far wall (slot N-1) stays put", "the dot sent to the new end slot is a leaf of the tree",
          "the dot sent to the new end slot was a neighbour of the slot-0 dot all along", "new leaf lands on the slot the end-dot vacated", "moved dots all tree-leaves", "moved dots form one connected piece of the tree"]:
    print("  %-75s %4d  %3.0f%%" % (k, C[k], 100 * C[k] / games))
print("  moved dots that are leaves of the tree: %.0f%%   (leaves among all dots: %.0f%%)" % (100 * C["moved dots that are leaves of the tree"] / C["moved dots in all"], 100 * C["tree leaves among all dots (for comparison)"] / C["all dots"]))
print("  average: dots moved %.1f, brackets whose number changes %.1f, connected pieces %.1f" % (C["moved dots in all"] / games, C["brackets whose number changes"] / games, C["pieces"] / games))
print("  cycle shapes (most common):", ", ".join("%s x%d" % ("+".join(map(str, c)), n) for c, n in cyc.most_common(8)))
