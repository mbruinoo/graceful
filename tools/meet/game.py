#!/usr/bin/env python3
"""Tree meet: the puzzle kit. One file, no dependencies.

A tree with n dots is laid on a line of slots numbered from 0. Each edge gets a number: the
distance between the slots of its two ends. An arrangement is SOLVED when the dots sit on
slots 0..n-1 (no empty slot) and every edge has a different number.

  python3 game.py trees                 list the trees (name, dots)
  python3 game.py edges T               print tree T's edges, one "a b" per line (dots are 0..n-1)
  python3 game.py new T                 start playing T by hand (random start); state is kept in game_state.json
  python3 game.py show                  show the current arrangement
  python3 game.py move D S              put dot D on slot S (if S is taken, the two dots swap)
  python3 game.py set S0 S1 ... Sn-1    put dot i on slot Si, all at once
  python3 game.py check T S0 S1 ...     the official check: is "dot i on slot Si" a solution of T?
Slots may run past n-1 while you work (the line just gets longer); a solution may not.
You do not have to play by hand: "edges" and "check" are all a program of your own needs.
"""
import json, random, sys
from collections import Counter
SIZES = [("t08", 8, 11), ("t12", 12, 12), ("t16", 16, 13), ("t24", 24, 14), ("t40", 40, 15), ("t80", 80, 16), ("t150", 150, 17), ("t300", 300, 18)]
def tree(name):
    for t, n, seed in SIZES:
        if t == name:
            r = random.Random(seed); return n, [(r.randrange(i), i) for i in range(1, n)]
    sys.exit("no such tree: " + name)
def report(name, pos):
    n, E = tree(name)
    if len(pos) != n: return False, "need %d slots, one per dot; got %d" % (n, len(pos))
    if len(set(pos)) != n or min(pos) < 0: return False, "two dots share a slot, or a slot is negative"
    c = Counter(abs(pos[a] - pos[b]) for a, b in E)
    clash = sum(v - 1 for v in c.values()); spare = max(pos) - (n - 1)
    line = {p: d for d, p in enumerate(pos)}
    txt = "line (slot:dot)  " + " ".join("%d:%s" % (s, line.get(s, ".")) for s in range(max(pos) + 1))
    txt += "\nedges (a-b=number)  " + " ".join("%d-%d=%d%s" % (a, b, abs(pos[a] - pos[b]), "*" if c[abs(pos[a] - pos[b])] > 1 else "") for a, b in E)
    txt += "\n%d edge number(s) repeated (marked *), %d empty slot(s) too many" % (clash, max(spare, 0))
    ok = clash == 0 and spare == 0
    return ok, txt + ("\nSOLVED" if ok else "\nnot solved yet")
def main(a):
    if not a or a[0] in ("-h", "help"): print(__doc__); return
    if a[0] == "trees":
        for t, n, _ in SIZES: print(t, n, "dots")
    elif a[0] == "edges":
        for x, y in tree(a[1])[1]: print(x, y)
    elif a[0] == "check": print(report(a[1], [int(x) for x in a[2:]])[1])
    else:
        if a[0] == "new":
            n, _ = tree(a[1]); p = list(range(n)); random.shuffle(p); st = {"tree": a[1], "pos": p}
        else:
            st = json.load(open("game_state.json")); p = st["pos"]
            if a[0] == "move":
                d, s = int(a[1]), int(a[2])
                if s in p: p[p.index(s)] = p[d]
                p[d] = s
            elif a[0] == "set": st["pos"] = [int(x) for x in a[1:]]
            elif a[0] != "show": sys.exit("unknown command; try: python3 game.py help")
        json.dump(st, open("game_state.json", "w")); print(st["tree"]); print(report(st["tree"], st["pos"])[1])
if __name__ == "__main__": main(sys.argv[1:])
