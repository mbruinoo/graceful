# pathrule.py N... : the zigzag recipe for paths, replayed from the definition of move D.
# Z(m) = 0, m, 1, m-1, 2, ...  (Rosa's labelling of the path with m edges; label sequence along the path).
# Claim: deleting both end vertices of Z(m) and closing up the labels gives comp(Z(m-2)) (comp: x -> m'-x),
# so read backwards, the path is built by D moves: Z(m-2) or its complement, then two new points (one at
# gap 0, one in the middle) carrying the two new end leaves.  Every placement in the chain is a Z or comp Z.
# For each N: build the chain upward from the seed (edge 0-1 for N even, 0-2-1 for N odd), choosing at each
# size whichever of Z / comp Z the chain needs, and replay every step: new points inserted at the stated gaps,
# old labels shifted, each new point a leaf on an old end vertex, lengths exactly 1..m once each, path.
import sys

def Z(m): return [j // 2 if j % 2 == 0 else m - j // 2 for j in range(m + 1)]
def comp(seq, m): return [m - x for x in seq]
def graceful_path(seq):
    m = len(seq) - 1
    return sorted(abs(seq[i] - seq[i + 1]) for i in range(m)) == list(range(1, m + 1)) and sorted(seq) == list(range(m + 1))

def chain(N):
    m = N - 1
    # target: Z(m) or comp Z(m); walk down peeling both ends; pick the one whose chain ends at the seed
    for start in (Z(m), comp(Z(m), m)):
        seqs = [start]; cur = start
        while len(cur) > 3 or (len(cur) == 3 and False):
            if len(cur) <= 3: break
            inner = cur[1:-1]; r = sorted(inner); rank = {x: i for i, x in enumerate(r)}
            cur = [rank[x] for x in inner]; seqs.append(cur)
        base = seqs[-1]
        if len(base) == 2 or base in ([0, 2, 1], [1, 2, 0]):
            return seqs[::-1]
    return None

def replay(seqs):
    gaps = []
    for k in range(1, len(seqs)):
        a, b = seqs[k - 1], seqs[k]; m0 = len(a) - 1; m = len(b) - 1
        if m != m0 + 2: return None
        new = sorted([b[0], b[-1]]); X, Y = new                     # new labels; gaps g1 = X, g2 = Y - 1
        g1, g2 = X, Y - 1
        sh = lambda z: z + (z >= g1) + (z >= g2)
        if [sh(z) for z in a] != b[1:-1]: return None              # old labels shifted exactly by the gap rule
        if not graceful_path(b): return None                       # lengths 1..m once each
        gaps.append((g1, g2))
    return gaps

if __name__ == '__main__':
    for N in map(int, sys.argv[1:]):
        s = chain(N)
        g = replay(s) if s else None
        ok = s is not None and g is not None and (s[0] in ([0, 1], [1, 0], [0, 2, 1], [1, 2, 0]))
        print(f'path n={N}: {"OK" if ok else "FAIL"}  steps={len(g) if g else None}  seed={s[0] if s else None}'
              + (f'  gaps(first 6)={g[:6]}  gaps(last 3)={g[-3:]}' if g else ''))
