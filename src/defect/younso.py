"""Part A: Younso's two-edge-arm example (hexagon:2612.01478v1, p. 4) and his Theorem 2 donor
(hexagon:2612.01473v1), recomputed with our conventions.  python3 younso.py [maxk]
Lines: a bijection pos[v] -> slots 0..m-1; graceful iff the m-1 edge lengths are distinct."""
import sys, itertools
from collections import Counter
import networkx as nx

def graceful_bijections(n, edges):
    """all bijections (as tuples pos[v]) with distinct edge lengths; DFS in BFS order"""
    adj = {v: [] for v in range(n)}
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    order, par = [0], {0: None}
    for v in order:
        for w in adj[v]:
            if w not in par: par[w] = v; order.append(w)
    pos = [None]*n; used = [False]*n; lens = [False]*n; out = []
    def rec(i):
        if i == n: out.append(tuple(pos)); return
        v = order[i]; p = par[v]
        for s in range(n):
            if used[s]: continue
            if p is not None:
                d = abs(s - pos[p])
                if lens[d]: continue
                lens[d] = True
            used[s] = True; pos[v] = s
            rec(i+1)
            used[s] = False
            if p is not None: lens[d] = False
        pos[v] = None
    rec(0); return out

def lengths(pos, edges): return [abs(pos[a]-pos[b]) for a, b in edges]
def is_graceful(pos, edges):
    L = lengths(pos, edges); return len(set(L)) == len(L)
def defect(pos, edges):
    m = len(pos); return (m-1) - len(set(lengths(pos, edges)))

def insert(pos, slot):
    """open a new slot at gap `slot` (0..m): old slots >= slot move up one"""
    return [s + (1 if s >= slot else 0) for s in pos]

def band(pos, edges):
    """(doubled, missing) multiset description"""
    m = len(pos); c = Counter(lengths(pos, edges))
    dbl = sorted(d for d, k in c.items() if k > 1 for _ in range(k-1))
    mis = [d for d in range(1, m) if d not in c]
    return tuple(dbl), tuple(mis)

def younso_example():
    # predecessor: A B C D u r + 4 leaves at A
    names = ['A', 'B', 'C', 'D', 'u', 'r', 'l1', 'l2', 'l3', 'l4']
    ix = {s: i for i, s in enumerate(names)}
    E = [('A','B'), ('B','C'), ('B','D'), ('C','u'), ('D','r')] + [('A', f'l{i}') for i in range(1, 5)]
    E = [(ix[a], ix[b]) for a, b in E]
    n = 10; r = ix['r']
    B = graceful_bijections(n, E)
    named = {p[:6] for p in B}           # orders of the named vertices (leaves at A interchangeable)
    print(f"predecessor: graceful bijections {len(B)}, orders of named vertices {len(named)}")
    # representative per named order (leaf slots are then forced as the remaining set; take any)
    rep = {}
    for p in B: rep.setdefault(p[:6], p)
    x, y = n, n+1
    E1 = E + [(r, x)]; E2 = E1 + [(x, y)]
    first = 0; second = 0; adj_joint = 0; sep_joint_orders = 0; sep_moves = []
    for key, p in rep.items():
        for g in range(n+1):
            q = insert(list(p), g) + [g]
            if is_graceful(q, E1):
                first += 1
                for h in range(n+2):
                    q2 = insert(q, h) + [h]
                    if is_graceful(q2, E2): second += 1
        ok_sep = False
        for s1 in range(n+2):                 # final slots of x, y in the 12-dot line
            for s2 in range(n+2):
                if s1 == s2: continue
                lo, hi = min(s1, s2), max(s1, s2)
                q = [s + (s >= lo) for s in p]; q = [s + (s >= hi) for s in q]
                q2 = q + [s1, s2]
                if is_graceful(q2, E2):
                    if hi - lo == 1: adj_joint += 1
                    else:
                        ok_sep = True; sep_moves.append((key, p, s1, s2, q2))
        sep_joint_orders += ok_sep
    print(f"graceful first insertions of x at r: {first}; graceful second insertions of y at x after them: {second}")
    print(f"joint insertions in adjacent slots: {adj_joint}; initial orders with a joint insertion in separated slots: {sep_joint_orders}"
          f" ({len(sep_moves)} joint moves)")
    # classify the separated joint moves
    cls = Counter()
    for key, p, s1, s2, q2 in sep_moves:
        mid = q2[:n] + [s1]                  # remove y: line of predecessor + x (on 11 dots after closing y's slot)
        mid = [s - (s > s2) for s in mid]
        dbl, mis = band(mid, E1)
        L = lengths(mid, E1); D = dbl[0] if len(dbl) == 1 else None; M = mis[0] if len(mis) == 1 else None
        kind = 'defect %d' % len(mis)
        if len(mis) == 1:
            # one band?  rows strictly between D and M shifted: for D<M lengths D+1..M-1 present once (always true at defect 1)
            kind += ', D=%d M=%d, %s band, width %d' % (D, M, 'down' if D < M else 'up', abs(M-D))
            kind += ', x-bracket=%d' % abs(mid[n] - mid[r])
        cls[(kind, 'slot gap %d' % abs(s1-s2), 'x below y' if s1 < s2 else 'x above y')] += 1
    for k, v in sorted(cls.items()): print('  ', v, k)
    # target tree
    T = nx.Graph(E2)
    return T, E2, sep_moves

def trees_from_brackets(s):
    G = nx.Graph()
    for tok in s.split():
        a, b = map(int, tok.split('-')); G.add_edge(a, b)
    return G

STUCK12 = ["3-4 3-5 5-8 2-6 2-7 1-7 1-8 1-9 0-9 0-10 0-11",
           "4-5 5-7 3-6 3-7 2-7 2-8 1-8 1-9 0-9 0-10 0-11",
           "5-6 2-4 7-10 3-7 6-11 2-8 1-8 1-9 0-9 0-10 0-11",
           "3-4 6-8 7-10 2-6 3-8 5-11 1-8 1-9 0-9 0-10 0-11"]

if __name__ == '__main__':
    T, E2, moves = younso_example()
    print("target: 12 vertices, degree sequence", sorted((d for _, d in T.degree()), reverse=True))
    for i, s in enumerate(STUCK12):
        print(f"  isomorphic to stuck tree {i+1} of the four at 12 dots:", nx.is_isomorphic(T, trees_from_brackets(s)))
