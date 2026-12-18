# C2. Dumas, Lemma 6.1 (p.11): fix p vertex-disjoint pendant paths a-x-y (deg x = 2, deg y = 1), delete x, y of each;
#  C = what is left, m = |T|-1.  For a VALID labelling f of C (distinct labels in 0..m, distinct lengths on C's edges),
#  with A = labels of the attachments, P = unused labels, D = unused lengths:
#  a partition of (A, P, D) into rows (a; x, y; |a-x|, |x-y|) gives a graceful labelling of T extending f.
# (i)  iff check by brute force, all trees n <= NI, p = 1, 2, every valid f of C: rows exist <=> some extension is graceful.
# (ii) How often is the core of a completion NOT graceful after compressing labels?  (Our move P / Lemma IC2 (c') needs
#      the compressed core to be graceful; Dumas's lemma does not.)  Every graceful labelling of every tree m <= MII,
#      every pendant 2-path; same count for single leaves, for comparison.
# usage: python3 c2_pathrows.py NI MII
import sys, itertools
import networkx as nx
from common import all_graceful, adjacency, is_graceful

NI, MII = int(sys.argv[1]), int(sys.argv[2])

def pendant_paths(adj):
    out = []
    for x in range(len(adj)):
        if len(adj[x]) == 2:
            for y in adj[x]:
                if len(adj[y]) == 1:
                    a = adj[x][0] if adj[x][1] == y else adj[x][1]
                    if len(adj[a]) >= 2:          # a-x-y is pendant; a is not itself the other end of a P3
                        out.append((a, x, y))
    return out

def rows_partition(A, P, D):
    """A: list of attachment labels (distinct); P, D sets of size 2|A|."""
    if not A: return True
    a = A[0]
    for x in P:
        d1 = abs(a - x)
        if d1 not in D: continue
        for y in P:
            if y == x: continue
            d2 = abs(x - y)
            if d2 == d1 or d2 not in D: continue
            if rows_partition(A[1:], P - {x, y}, D - {d1, d2}): return True
    return False

# (i)
tot = agree = 0
for n in range(4, NI + 1):
    m = n - 1
    for T in nx.nonisomorphic_trees(n):
        adj = [list(T.neighbors(v)) for v in range(n)]
        pp = pendant_paths(adj)
        for p in (1, 2):
            for S in itertools.combinations(pp, p):
                verts = [v for t in S for v in t]
                if len(set(verts)) != 3 * p: continue
                drop = {t[1] for t in S} | {t[2] for t in S}
                C = [v for v in range(n) if v not in drop]
                CE = [(a, b) for a, b in T.edges() if a not in drop and b not in drop]
                for labs in itertools.permutations(range(m + 1), len(C)):
                    f = dict(zip(C, labs))
                    Ls = [abs(f[a] - f[b]) for a, b in CE]
                    if len(set(Ls)) != len(Ls): continue
                    A = [f[t[0]] for t in S]
                    P = set(range(m + 1)) - set(labs); Dd = set(range(1, m + 1)) - set(Ls)
                    lhs = rows_partition(A, P, Dd)
                    rhs = False
                    for q in itertools.permutations(sorted(P)):
                        g = dict(f)
                        for i, t in enumerate(S):
                            g[t[1]], g[t[2]] = q[2 * i], q[2 * i + 1]
                        if is_graceful([(g[a], g[b]) for a, b in T.edges()], n):
                            rhs = True; break
                    tot += 1; agree += (lhs == rhs)
                    if lhs != rhs: print('MISMATCH', sorted(T.edges()), S, f, lhs, rhs)
print(f'(i) n<={NI}, p in {{1,2}}: {tot} (tree, path set, valid f) cases, {agree} agree, {tot-agree} mismatch')

# (ii)
def compress_graceful(E, gone, n):
    keep = [v for v in range(n) if v not in gone]
    r = {v: i for i, v in enumerate(keep)}
    E2 = [(r[a], r[b]) for a, b in E if a not in gone and b not in gone]
    return is_graceful(E2, len(keep))

for m in range(3, MII + 1):
    n = m + 1
    P2 = [0, 0]; L1 = [0, 0]
    for E in all_graceful(m):
        adj = adjacency(E, n)
        for (a, x, y) in pendant_paths(adj):
            P2[compress_graceful(E, {x, y}, n)] += 1
        for y in range(n):
            if len(adj[y]) == 1:
                L1[compress_graceful(E, {y}, n)] += 1
    print(f'(ii) m={m}: pendant 2-paths in graceful labellings: core graceful after compressing {P2[1]}, NOT graceful {P2[0]}'
          f' ({100*P2[0]/max(1,sum(P2)):.1f}%);  single leaves: {L1[1]} / NOT {L1[0]} ({100*L1[0]/max(1,sum(L1)):.1f}%)')
