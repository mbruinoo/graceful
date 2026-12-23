"""Read labellings dumped by check.cpp (DUMP=file) and test them from the definition, sharing no code with it.
Line: word node place kind(s spine, l leaf type) place-of-node-0 place-of-node-1 ...   Nodes: spine in order, then leaves in order."""
import sys
n_ok = bad = 0; big = 0
for line in open(sys.argv[1]):
    w, u, x, kind, *pl = line.split(); u, x, pl = int(u), int(x), list(map(int, pl))
    edges = [(i, i + 1) for i in range(len(w) - 1)]; side = [i % 2 for i in range(len(w))]; asked = [u] if kind == 's' else []
    for i, c in enumerate(w):
        for _ in range(int(c)):
            if kind == 'l' and u // 2 == i: asked.append(len(side))
            edges.append((i, len(side))); side.append(1 - i % 2)
    n = len(side); lab = [p if s == 0 else n - 1 - p for p, s in zip(pl, side)]; low = side.count(0)
    ok = len(pl) == n and sorted(lab) == list(range(n)) and sorted(abs(lab[a] - lab[b]) for a, b in edges) == list(range(1, n))
    ok = ok and all((lab[a] < low) != (lab[b] < low) for a, b in edges) and any(pl[v] == x for v in asked)
    n_ok += ok; bad += not ok; big = max(big, n)
print(f"{sys.argv[1].split('/')[-1]}: {n_ok} labellings right, {bad} wrong, largest {big} nodes")
sys.exit(bad > 0)
