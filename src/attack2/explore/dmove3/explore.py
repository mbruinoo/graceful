# explore.py : how far does the block-zigzag family reach?
#
#   python3 explore.py variants AMAX BMAX   the same three-block formula with c = b (b odd) and c = b+2 (b even):
#                                           is that labelling D-buildable by ANY peel order?  (exact DFS)
#   python3 explore.py zfour TMAX           T = Z(t) path, v = its vertex with the top label (position 1):
#                                           is T_0 = S(1, 1, t-1) (v on top, leaf 0) D-buildable?  If so, the
#                                           layer lemma gives S(1, t-1, b, b+1) for every b.
#   python3 explore.py four XMAX CAP        S(x, y, b, b+1): search graceful labellings of the path T (legs x, y at v,
#                                           v on the top label), up to CAP labellings each, for one with T_0 buildable
#   python3 explore.py consec KMAX CAP      four consecutive legs S(k, k+1, k+2, k+3), all three pairings
#   python3 explore.py star SMAX            T = star K_{1,s}, centre on top: S(1^s, b, b+1)
#   python3 explore.py three XMAX CAP       five legs S(x, y, z, b, b+1) with T = S(x, y, z), small cases
#
# "D-buildable" for a labelled tree means: some sequence of backward D steps (delete two leaves that are not
# adjacent, compact the labels, stay graceful) reaches the edge 0-1, the path 0-2-1, or its complement 2-0-1
# (complementing the whole chain turns that into a chain from 0-2-1; Lemma 6 of PROOF.txt).
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)
from check import graceful, compact, canon, layer, path_edges

SEEDS = {((0, 1),), ((0, 2), (1, 2)), ((0, 1), (0, 2))}

@lru_cache(maxsize=None)
def buildable(key):
    E = list(key)
    if len(E) <= 2: return key in SEEDS
    adj = {}
    for x, y in E: adj.setdefault(x, set()).add(y); adj.setdefault(y, set()).add(x)
    lv = sorted(v for v in adj if len(adj[v]) == 1)
    for i in range(len(lv)):
        for j in range(i + 1, len(lv)):
            X, Y = lv[i], lv[j]
            if Y in adj[X]: continue
            E1, _ = compact(E, [X, Y])
            if graceful(E1) and buildable(tuple(canon(E1))): return True
    return False

def B(E): return buildable(tuple(canon(E)))

def formula(a, b, c):
    m = a + b + c; C = a + b + 1
    A = [C - a + i // 2 if i % 2 == 0 else C - 1 - i // 2 for i in range(a)]
    Bl = [b - i // 2 if i % 2 == 0 else C + 1 + i // 2 for i in range(b)]
    Cc = [i // 2 if i % 2 == 0 else m - i // 2 for i in range(c)]
    E = []
    for L in (A, Bl, Cc):
        p = C
        for x in L: E.append((p, x)); p = x
    return E

def spider_tree(legs):
    """adjacency of a spider, centre 0, legs in the given order"""
    adj = {0: []}; nxt = 1
    for L in legs:
        p = 0
        for _ in range(L):
            adj[nxt] = [p]; adj[p].append(nxt); p = nxt; nxt += 1
    return adj

def labellings_top(adj, v, cap):
    """graceful labellings f of the tree with f(v) = m (top), yielded as edge lists; at most cap of them"""
    n = len(adj); m = n - 1
    order = [v]; par = {v: None}
    for u in order:
        for w in adj[u]:
            if w not in par: par[w] = u; order.append(w)
    f = {v: m}; usedL = [False] * (m + 1); usedD = [False] * (m + 1); usedL[m] = True
    out = []
    def rec(i):
        if len(out) >= cap: return
        if i == n:
            out.append([(f[u], f[par[u]]) for u in order[1:]]); return
        u = order[i]; fp = f[par[u]]
        # strongest constraint first: the largest unused length must be realised somewhere; cheap check
        for l in range(m + 1):
            if usedL[l]: continue
            d = abs(l - fp)
            if d == 0 or usedD[d]: continue
            usedL[l] = usedD[d] = True; f[u] = l
            rec(i + 1)
            usedL[l] = usedD[d] = False; del f[u]
            if len(out) >= cap: return
    rec(1)
    return out

def T0_of(TE):
    t = len(TE); return layer(TE, t, 0)[0]

def search_T(adj, v, cap):
    """first labelling of T (v on top) whose T_0 is D-buildable; returns (found, tried)"""
    labs = labellings_top(adj, v, cap)
    for k, TE in enumerate(labs):
        if B(T0_of(TE)): return TE, k + 1
    return None, len(labs)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'variants':
        A, Bm = int(sys.argv[2]), int(sys.argv[3])
        for dc, par in ((0, 1), (2, 0)):
            res = {}
            for b in range(1, Bm + 1):
                if b % 2 != par: continue
                row = ''
                for a in range(1, A + 1):
                    E = formula(a, b, b + dc)
                    assert graceful(E)
                    row += '#' if B(E) else '.'
                res[b] = row
            print(f'c = b+{dc}:  rows b, columns a = 1..{A};  # = this labelling is D-buildable')
            for b, row in res.items(): print(f'  b={b:2d} {row}')
    elif mode == 'zfour':
        T = int(sys.argv[2]); bad = []
        for t in range(2, T + 1):
            z = [j // 2 if j % 2 == 0 else t - j // 2 for j in range(t + 1)]   # Z(t), top label t at position 1
            if not B(T0_of(path_edges(z))): bad.append(t)
            buildable.cache_clear()
        print(f'zfour: t = 2..{T}: T_0 not buildable for t in {bad}')
    elif mode == 'four':
        X, cap = int(sys.argv[2]), int(sys.argv[3])
        print(f'S(x, y, b, b+1) via T = path with legs x, y at v on top; cap {cap} labellings; '
              f'entry = labellings tried until success, - = none in cap')
        for x in range(1, X + 1):
            row = []
            for y in range(x, X + 1):
                adj = spider_tree([x, y]); TE, k = search_T(adj, 0, cap)
                row.append(f'{k:4d}' if TE else '   -')
                buildable.cache_clear()
            print(f'  x={x:2d} y={x}..{X}:', ''.join(row))
    elif mode == 'consec':
        K, cap = int(sys.argv[2]), int(sys.argv[3])
        for k in range(1, K + 1):
            legs = [k, k + 1, k + 2, k + 3]; res = []
            for p in range(3):
                rest = [L for i, L in enumerate(legs) if i not in (p, p + 1)]
                TE, tried = search_T(spider_tree(rest), 0, cap)
                res.append(f'pair ({legs[p]},{legs[p+1]}): ' + (f'yes ({tried} tried)' if TE else f'no in {tried}'))
                buildable.cache_clear()
            print(f'S{tuple(legs)} n={sum(legs)+1}:', ' | '.join(res))
    elif mode == 'star':
        S = int(sys.argv[2]); bad = []
        for s in range(1, S + 1):
            TE = [(s, i) for i in range(s)]
            if not B(T0_of(TE)): bad.append(s)
        print(f'star: s = 1..{S}: T_0 not buildable for {bad}')
    elif mode == 'three':
        X, cap = int(sys.argv[2]), int(sys.argv[3])
        for x in range(1, X + 1):
            for y in range(x, X + 1):
                for z in range(y, X + 1):
                    TE, tried = search_T(spider_tree([x, y, z]), 0, cap)
                    print(f'  T = S({x},{y},{z}):', f'yes ({tried} tried)' if TE else f'no in {tried}')
                    buildable.cache_clear()
