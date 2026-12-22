#!/usr/bin/env python3
"""lists.py OUTDIR NMAX : make the failing-tree list and the summary table from the search results in OUTDIR, and
compare with the list that Van Bussel's rule gives.  Every comparison is an assert: if this ends, all of them held.
Only the function by_rule() knows the rule; the list itself is made from the search output alone."""
import sys, glob, collections, subprocess
def graph(edges, n):
    g = [set() for _ in range(n)]
    for x, y in edges: g[x].add(y); g[y].add(x)
    return g
def code(g, v, p=-1): return "(" + "".join(sorted(code(g, w, v) for w in g[v] if w != p)) + ")"   # rooted tree, up to isomorphism
def graph6(edges, n):
    E = {(min(e), max(e)) for e in edges}
    bits = [(i, j) in E for j in range(n) for i in range(j)]; bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + "".join(chr(63 + sum(b << (5 - k) for k, b in enumerate(bits[i:i + 6]))) for i in range(0, len(bits), 6))
def canonical(g6):   # nauty's canonical form, one per input graph
    return subprocess.run(["nauty-labelg", "-qg"], input="\n".join(g6) + "\n", text=True, capture_output=True, check=True).stdout.split()
def read_back(g6):   # the edges of each graph6 string, as nauty itself reads them
    t = iter(subprocess.run(["nauty-showg", "-eq"], input="\n".join(g6) + "\n", text=True, capture_output=True, check=True).stdout.split())
    for n in t: yield sorted(tuple(sorted((int(next(t)), int(next(t))))) for _ in range(int(next(t))))
# ---- what the search found ----
def from_search(out, n):
    rows, total = [], collections.Counter()
    for f in glob.glob(f"{out}/r{n}.*"):
        if f.endswith(".tmp"): continue
        for line in open(f):
            if line[0] == "F":
                _, bad, par = line.split("|"); par = [int(x) - 1 for x in par.split()]; assert len(par) == n
                rows.append(([(p, i) for i, p in enumerate(par) if p >= 0], [int(x) - 1 for x in bad.split()]))
            else: total.update({k: int(v) for k, v in (x.split("=") for x in line.split()[1:]) if k not in ("n", "maxsteps")})
    return rows, total
def shape(edges, n, bad):   # read a, b, t off the tree: walk from a failing node along bare nodes to a node v between two stars
    g, found = graph(edges, n), set()
    for r in bad:
        prev, v, t = -1, r, 0
        while True:
            nb = [w for w in g[v] if w != prev]
            if len(nb) == 2:
                s = [len(g[u]) - 1 for u in nb if len(g[u]) > 1 and all(len(g[x]) == 1 for x in g[u] - {v})]
                if len(s) == 2: found.add((min(s), max(s), t))
            if len(nb) != 1: break
            prev, v, t = v, nb[0], t + 1
    assert len(found) == 1, "a failing tree of another shape"
    return found.pop()
# ---- what the rule says ----
def v_can_be_0(a, b):   # Van Bussel's test for v between stars with a and b leaves, m = a + b + 2 edges
    m = a + b + 2
    return any(m % d == 0 and any(m // d - 2 + j in (a, b) for j in range(0, d, 2 if d % 2 else 1)) for d in range(1, m // 2 + 1))
def by_rule(n):
    for s in range(2, n - 2):
        for a in range(1, s // 2 + 1):
            b, t = s - a, n - 3 - s
            if v_can_be_0(a, b): continue
            u, v, w = 0, 1, 2; E = [(u, v), (v, w)] + [(u, 3 + i) for i in range(a)] + [(w, 3 + a + i) for i in range(b)]
            end = v
            for i in range(t): E.append((end, 3 + s + i)); end = 3 + s + i
            g = graph(E, n); c = code(g, end)
            yield E, [x for x in range(n) if code(g, x) == c], (a, b, t)   # the end of the tail and its mirror images
# ---- known counts: rooted trees A000081, trees A000055, from their classical recurrences ----
def known(N):
    r = [0, 1]
    for n in range(1, N): r.append(sum(sum(d * r[d] for d in range(1, k + 1) if k % d == 0) * r[n + 1 - k] for k in range(1, n + 1)) // n)
    t = [1] + [r[n] - (sum(r[i] * r[n - i] for i in range(1, n)) - (r[n // 2] if n % 2 == 0 else 0)) // 2 for n in range(1, N + 1)]
    return r, t
if __name__ == "__main__":
    out, N = sys.argv[1], int(sys.argv[2])
    times = {}
    for line in open(f"{out}/times.txt"): d = dict(x.split("=") for x in line.split() if "=" in x); times[int(d["n"])] = (d["seconds"], "-fast" in line)
    R, T = known(N); lines, table, before = [], [(0, 1, 0, 0, 0, 0, 0, "-", "the empty tree has no node")], set()
    for n in range(1, N + 1):
        rows, tot = from_search(out, n); fast = times[n][1]
        assert (tot["trees"], tot["kinds"], tot["nodes"]) == (T[n], R[n], n * T[n]), n
        assert fast or tot["searched"] == tot["nodes"]
        assert tot["fail"] == len(rows) and tot["failnodes"] == sum(len(b) for _, b in rows)
        L = sorted((shape(E, n, bad), graph6(E, n), E, bad) for E, bad in rows); L.sort(key=lambda x: (-x[0][2], x[0]))
        # search = rule: same rooted trees (tree, failing node), same shape numbers, same trees by nauty's canonical form
        rule = list(by_rule(n)); key = lambda E, bad: tuple(sorted(code(graph(E, n), x) for x in bad))
        S1 = sorted((key(E, bad), s) for s, _, E, bad in L); S2 = sorted((key(E, bad), s) for E, bad, s in rule)
        assert S1 == S2 and len({k for k, _ in S1}) == len(S1), n
        if rows:
            c1, c2 = canonical([x[1] for x in L]), canonical([graph6(E, n) for E, _, _ in rule])
            assert sorted(c1) == sorted(c2) and len(set(c1)) == len(c1) == len(L), n
            assert list(read_back([x[1] for x in L])) == [sorted(tuple(sorted(e)) for e in x[2]) for x in L], n   # graph6 column = edge column
        # leaf peel, tested on the direct results: a leaf fails at n nodes exactly if its neighbor fails at n-1 without it
        now, leaf, grown = set(), set(), set()
        for _, _, E, bad in L:
            g = graph(E, n)
            for x in bad:
                now.add(code(g, x))
                if len(g[x]) == 1: leaf.add(code(g, x))
        grown = {"(" + c + ")" for c in before}   # a new leaf on the failing node, seen from the new leaf
        assert leaf == grown, n
        assert all(len({code(graph(E, n), x) for x in bad}) == 1 for _, _, E, bad in L)   # one failing kind per tree
        before = now
        for (a, b, t), g6, E, bad in L: lines.append((n, g6, " ".join(f"{x}-{y}" for x, y in E), ",".join(map(str, bad)), a, b, t))
        table.append((n, tot["trees"], tot["kinds"], tot["nodes"], tot["searched"], len(L), tot["failnodes"], times[n][0], "-fast" if fast else ""))
    with open("a373721_failing.txt", "w") as f:
        f.write(open("header.txt").read().format(N=N, total=len(lines)))
        for l in lines: print(*l, sep=" | ", file=f)
    with open("a373721_summary.txt", "w") as f:
        f.write(open("header_summary.txt").read())
        row = "{:>2} {:>10} {:>11} {:>11} {:>11} {:>5} {:>10} {:>9}  {}"
        print(row.format("n", "trees", "kinds", "nodes", "searched", "a(n)", "failnodes", "seconds", "note").rstrip(), file=f)
        for t in table: print(row.format(*t).rstrip(), file=f)
    print(len(lines), "failing trees; all comparisons held;  a(0.. ) =", ", ".join(str(t[5]) for t in table))
