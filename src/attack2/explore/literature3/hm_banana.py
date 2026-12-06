"""Hrnciar-Monoszova labelling of banana trees with odd apex degree m = 2k+1,
reconstructed from Superdock's restatement (arXiv:1403.1564, proof of
Thm 2.49, case h odd, with a = m; the original preprint could not be opened):

  apex 0; mids [1,k] u [n-k,n] (what the transfer 0 -> n leaves at 0);
  hubs v_1..v_m = n-k-1, k+1, n-k-2, k+2, ..., n-2k, 2k, n-2k-1 (one left
  at each mid by the first-type transfers n -> 1 -> n-1 -> 2 -> ...);
  hub leaves: the block [2k+1, n-2k-2], starting at v_1 and moved on by
  transfers v_1 -> v_2 -> ... -> v_m (Hrnciar-Haviar Lemma: leaves x, x'
  with x + x' = v_j + v_{j+1} may move together; a single x with
  2x = v_j + v_{j+1} may move alone).

We search over such transfer sequences for the prescribed star sizes, check
the result is graceful, and test whether edge lengths decrease along every
path from the vertex labelled 0.  The skeleton alone already decides the
growth test: mid 1 hangs from 0 by an edge of length 1 and carries a hub.
"""
import itertools
import random
import sys


def standard_sequence(n):
    seq, lo, hi = [0], 1, n
    while lo <= hi:
        seq.append(hi); hi -= 1
        if lo <= hi:
            seq.append(lo); lo += 1
    return seq


def build(n, counts):
    """Standard sequence 0 -> n -> 1 -> n-1 -> ...; vertex seq[j] keeps
    counts[j] of its current leaves, the rest move on (Hrnciar-Haviar
    lemma: x and s-x move together, s = seq[j] + seq[j+1]; x = s/2 alone).
    Yields edge lists."""
    seq = standard_sequence(n)

    def rec(j, active):
        v = seq[j]
        if j == len(counts) - 1:
            if len(active) == counts[j]:
                yield [(v, x) for x in active]
            return
        s = v + seq[j + 1]
        A = set(active)
        single = [x for x in A if 2 * x == s]
        prs = sorted({(min(x, s - x), max(x, s - x)) for x in A
                      if s - x in A and 2 * x != s})
        fixed = [x for x in A if (s - x) not in A]
        for ks in ([0, 1] if single else [0]):
            need = counts[j] - len(fixed) - ks
            if need < 0 or need % 2:
                continue
            for kept in itertools.combinations(prs, need // 2):
                stay = fixed + (single if ks else []) + [x for p in kept for x in p]
                move = sorted(A - set(stay))
                if seq[j + 1] in move:   # the target may not be a moved leaf
                    continue
                for rest in rec(j + 1, move):
                    yield [(v, x) for x in stay] + rest

    yield from rec(0, list(range(1, n + 1)))


def shape(edges, n):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    mids = adj[0]
    out = []
    for c in mids:
        ch = [w for w in adj[c] if w != 0]
        if len(ch) != 1:
            return None
        h = ch[0]
        lv = [w for w in adj[h] if w != c]
        if any(len(adj[w]) != 1 for w in lv):
            return None
        out.append(len(lv))
    return sorted(out)


def violations(edges):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    bad, stack = [], [(0, None, 10 ** 9)]
    while stack:
        v, p, L = stack.pop()
        for w in adj[v]:
            if w != p:
                if abs(v - w) >= L:
                    bad.append((p, v, w))
                stack.append((w, v, abs(v - w)))
    return bad


if __name__ == "__main__":
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    total = found = growth = 0
    for k in (1, 2):
        m = 2 * k + 1
        for _ in range(6):
            sizes = [random.randint(1, 3) for _ in range(m)]
            star = [s + 1 for s in sizes]
            order = sorted(range(m), key=lambda i: (star[i] % 2, star[i] == 1))
            sz = [sizes[i] for i in order]
            n = 2 * m + sum(sz)
            counts = [m] + [1] * m + sz
            total += 1
            res = None
            for E in build(n, counts):
                if shape(E, n) == sorted(sz):
                    res = E
                    break
            if res is None:
                print(f"m={m} sizes={sz}: no transfer sequence of this form found")
                continue
            assert sorted(abs(a - b) for a, b in res) == list(range(1, n + 1))
            found += 1
            v = violations(res)
            growth += not v
            mids = sorted(b for a, b in res if a == 0)
            print(f"m={m} hub sizes={sz} n={n}: graceful, apex 0, mids {mids}; decreasing from 0: {not v}; first break {v[:1]}")
    print(f"cases {total}, labelled {found}, decreasing-from-0 {growth}")
