#!/usr/bin/env python3
"""Check of the odd-even law (notes/proofs/odd_even_B_30dec.md).
All trees on 2..N nodes, all graceful labellings with numbers 0..n-1. Standard library only."""
import sys

def canon(adj):
    def enc(v, p):
        return "(" + "".join(sorted(enc(w, v) for w in adj[v] if w != p)) + ")"
    return min(enc(r, -1) for r in range(len(adj)))

def trees(N):
    """Every tree on n nodes is a tree on n-1 nodes plus a leaf."""
    level = [[[]]]
    for n in range(2, N + 1):
        seen = {}
        for t in level:
            for v in range(n - 1):
                a = [list(x) for x in t] + [[v]]
                a[v].append(n - 1)
                seen.setdefault(canon(a), a)
        level = list(seen.values())
        yield n, level

def graceful(adj):
    n = len(adj)
    order, par = [0], [-1]
    for i in range(n):
        v = order[i]
        for w in adj[v]:
            if w != par[i]:
                order.append(w)
                par.append(v)
    f, used, lengths = [None] * n, set(), set()
    def go(i):
        if i == n:
            yield tuple(f)
            return
        v = order[i]
        for x in range(n):
            if x in used:
                continue
            d = abs(x - f[par[i]]) if i else 0
            if d in lengths:
                continue
            f[v] = x
            used.add(x)
            if i:
                lengths.add(d)
            yield from go(i + 1)
            used.discard(x)
            if i:
                lengths.discard(d)
    yield from go(0)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 11
EXPECTED_TREES = [1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551]   # OEIS A000055 from n=2
bad = 0
ctl = {"other edge": None, "exactly two dropped": None, "one end even only": None}
print("n trees labellings hyp_trees(adjacent) pair_trees(any) violations")
for n, level in trees(N):
    assert len(level) == EXPECTED_TREES[n - 2], (n, len(level))
    nlab = hyp = pairs = viol = 0
    for adj in level:
        edges = [(a, b) for a in range(n) for b in adj[a] if a < b]
        even = [v for v in range(n) if len(adj[v]) % 2 == 0]
        two = len(even) == 2
        adjacent = two and even[1] in adj[even[0]]
        if two:
            assert n % 2 == 0
            pairs += 1
            hyp += adjacent
        longest = set()
        for f in graceful(adj):
            nlab += 1
            # the general identity: numbers on even-degree nodes add up to an even number
            if sum(f[v] for v in even) % 2:
                viol += 1
            if two:
                u, w = even
                d = abs(f[u] - f[w])
                if d % 2 or (adjacent and d == n - 1):
                    viol += 1
            longest.update(e for e in edges if abs(f[e[0]] - f[e[1]]) == n - 1)
        # controls: false claims "this edge is never the longest"
        for e in longest:
            k = sum(x in even for x in e)
            w = (n, adj, e)
            if adjacent and set(e) != set(even):
                ctl["other edge"] = ctl["other edge"] or w
            if not two and k == 2:
                ctl["exactly two dropped"] = ctl["exactly two dropped"] or w
            if k == 1:
                ctl["one end even only"] = ctl["one end even only"] or w
        if adjacent:
            assert tuple(sorted(even)) not in longest
    bad += viol
    print(n, len(level), nlab, hyp, pairs, viol, flush=True)
for name, w in ctl.items():
    if w:
        n, adj, e = w
        print("control '%s' fails as it must: n=%d edges=%s edge %s is longest somewhere"
              % (name, n, [(a, b) for a in range(n) for b in adj[a] if a < b], e))
    else:
        print("control '%s' did NOT fail" % name)
ok = bad == 0 and all(ctl.values())
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
