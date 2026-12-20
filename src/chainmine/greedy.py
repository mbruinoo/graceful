"""Greedy build policies (no backtracking, fixed tie-break), free line (label 0 not pinned), start edge = max-degree vertex + its max-degree neighbour.
usage: greedy.py small NMAX | greedy.py rand COUNT NMIN NMAX SEED   -> per policy: trees built / total, smallest failing tree, mean dots short"""
import sys, random, itertools
from multiprocessing import Pool
def moves(line, adj, placed, wantD):
    m = len(line); pos = {v: i for i, v in enumerate(line)}
    br = [(min(pos[a], pos[b]), max(pos[a], pos[b])) for a in line for b in adj[a] if b in placed and a < b]
    out = []
    # L: gap g (new slot g, 0..m)
    for g in range(m + 1):
        C = [hi - lo for lo, hi in br if lo < g <= hi]; c = len(C)
        if c and min(C) != m - c: continue
        d = m - c
        for p in ((g - d,) if g - d == g + d - 1 else (g - d, g + d - 1)):
            if 0 <= p < m and (p < g if p == g - d else p >= g) and d >= 1:
                u = line[p]
                for w in adj[u]:
                    if w not in placed: out.append(("L", (g,), ((w, u),)))
    if wantD and m >= 2:
        fr = [(w, u) for u in placed for w in adj[u] if w not in placed]
        for g1 in range(m + 1):
            for g2 in range(g1, m + 1):
                np_ = [z + (g1 <= z) + (g2 <= z) for z in range(m)]
                seen = set(); ok = True
                for lo, hi in br:
                    l = np_[hi] - np_[lo]
                    if l in seen: ok = False; break
                    seen.add(l)
                if not ok: continue
                miss = [x for x in range(1, m + 2) if x not in seen]
                if len(miss) != 2: continue
                X1, X2 = g1, g2 + 1
                for f1, f2 in ((miss[0], miss[1]), (miss[1], miss[0])):
                    for s1 in (-1, 1):
                        for s2 in (-1, 1):
                            q1 = X1 + s1 * f1; q2 = X2 + s2 * f2   # new-numbering slots of parents
                            def old(q, X):  # new slot -> old slot or None
                                if q < 0 or q > m + 1 or q == X1 or q == X2: return None
                                return q - (X1 < q) - (X2 < q)
                            o1, o2 = old(q1, X1), old(q2, X2)
                            if o1 is None or o2 is None or not (0 <= o1 < m and 0 <= o2 < m): continue
                            for w1 in adj[line[o1]]:
                                if w1 in placed: continue
                                for w2 in adj[line[o2]]:
                                    if w2 in placed or w2 == w1: continue
                                    out.append(("D", (g1, g2), ((w1, line[o1]), (w2, line[o2]))))
    return out
def apply(line, mv):
    kind, gs, ws = mv; new = list(line)
    if kind == "L": new.insert(gs[0], ws[0][0])
    else:
        # D: leaf1 at new slot g1, leaf2 at new slot g2+1  (ws order matches X1, X2 by construction)
        new.insert(gs[0], ws[0][0]); new.insert(gs[1] + 1, ws[1][0])
    return new
def check(line, adj):
    pos = {v: i for i, v in enumerate(line)}
    ls = sorted(abs(pos[a] - pos[b]) for a in line for b in adj[a] if b in pos and a < b)
    return ls == list(range(1, len(line)))
def features(tree, st, mv):
    adj, dep, sub = tree["adj"], tree["dep"], tree["sub"]; line = st; m = len(line)
    kind, gs, ws = mv
    mid = sum(abs(2 * g - m) for g in gs)
    return dict(kind=0 if kind == "L" else 1, mid=mid, end=-mid, depth=sum(dep[w] for w, _ in ws), subsz=-sum(sub[w] for w, _ in ws),
                subsmall=sum(sub[w] for w, _ in ws), pdeg=-sum(len(adj[u]) for _, u in ws), gsum=sum(gs))
POL = {  # name: (needD_always, key over features)
 "L-first,central": (0, lambda f, nx: (f["kind"], f["mid"])),
 "L-first,end-most": (0, lambda f, nx: (f["kind"], f["end"])),
 "D-first,central": (1, lambda f, nx: (-f["kind"], f["mid"])),
 "L-first,BFS-depth,central": (0, lambda f, nx: (f["kind"], f["depth"], f["mid"])),
 "L-first,big-subtree,central": (0, lambda f, nx: (f["kind"], f["subsz"], f["mid"])),
 "L-first,small-subtree,central": (0, lambda f, nx: (f["kind"], f["subsmall"], f["mid"])),
 "L-first,parent-deg-max,central": (0, lambda f, nx: (f["kind"], f["pdeg"], f["mid"])),
 "L-first,big-subtree,end-most": (0, lambda f, nx: (f["kind"], f["subsz"], f["end"])),
 "L-first,big-subtree,small-gapsum": (0, lambda f, nx: (f["kind"], f["subsz"], f["gsum"])),
 "L-first,big-subtree,BFS,central": (0, lambda f, nx: (f["kind"], f["subsz"], f["depth"], f["mid"])),
 "any,big-subtree,central": (1, lambda f, nx: (f["subsz"], f["kind"], f["mid"])),
 "any,max-next-L (lookahead)": (1, lambda f, nx: (-nx, f["kind"], f["mid"])),
 "any,min-orphans (zb score)": (1, lambda f, nx: (nx, f["kind"], f["mid"])),
}
def prep(E):
    adj = {}
    for a, b in E: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    r = max(adj, key=lambda v: len(adj[v])); s = max(adj[r], key=lambda v: len(adj[v]))
    par = {r: None, s: r}; dep = {r: 0, s: 0}; order = [r, s]   # root the tree at the start edge
    for v in order:
        for w in adj[v]:
            if w not in par: par[w] = v; dep[w] = dep[v] + 1; order.append(w)
    sub = {v: 1 for v in par}
    for v in reversed(order):
        if par[v] is not None and not (v == s): sub[par[v]] += sub[v]
    return dict(adj=adj, dep=dep, sub=sub, start=(r, s))
def run(tree, pol, rnd=None):
    adj = tree["adj"]; n = len(adj); line = list(tree["start"]); placed = set(line); needD, key = POL[pol] if pol != "random" else (1, None)
    while len(line) < n:
        mv = moves(line, adj, placed, needD or True if pol != "L-first,central" else False) if False else None
        mv = moves(line, adj, placed, True) if needD else moves(line, adj, placed, False)
        if not mv and not needD: mv = moves(line, adj, placed, True)
        if not mv: return len(line)
        if pol == "random": best = rnd.choice(mv)
        else:
            sc = []
            for x in mv:
                nx = 0
                if pol.startswith("any,"):
                    nl = apply(line, x); np_ = placed | {w for w, _ in x[2]}
                    nxm = moves(nl, adj, np_, False); nx = len({(a[1][0], a[2][0][0]) for a in nxm}) if "max-next" in pol else len({a[2][0][1] for a in nxm})
                    if "orphans" in pol:
                        opn = sum(1 for u in np_ if any(w not in np_ for w in adj[u])); nx = opn - len({a[2][0][1] for a in nxm})
                sc.append((key(features(tree, line, x), nx), x[1], tuple(w for w, _ in x[2])))
            best = mv[min(range(len(mv)), key=lambda i: sc[i])]
        line = apply(line, best); placed |= {w for w, _ in best[2]}
        assert check(line, adj), (best, line)
    return n
def job(a):
    tag, E = a; tree = prep(E); rnd = random.Random(1)
    return tag, len(tree["adj"]), {p: run(tree, p, rnd) for p in list(POL) + ["random"]}
if __name__ == "__main__":
    import networkx as nx
    items = []
    if sys.argv[1] == "small":
        for n in range(3, int(sys.argv[2]) + 1):
            for i, T in enumerate(nx.nonisomorphic_trees(n)): items.append(("t%d_%d" % (n, i), list(T.edges())))
    else:
        cnt, a, b, seed = map(int, sys.argv[2:6]); rng = random.Random(seed)
        for i in range(cnt):
            n = rng.randint(a, b); T = nx.random_labeled_tree(n, seed=rng.randint(0, 10**9)); items.append(("r%d_%d" % (n, i), list(T.edges())))
    with Pool(4) as P: res = P.map(job, items, chunksize=4)
    print("trees", len(res), "sizes", min(r[1] for r in res), "..", max(r[1] for r in res))
    for p in list(POL) + ["random"]:
        ok = [r for r in res if r[2][p] == r[1]]; bad = [r for r in res if r[2][p] != r[1]]
        sm = min(bad, key=lambda r: (r[1], r[0])) if bad else None
        print("%-34s built %d/%d (%.1f%%)  smallest fail: %s  mean short %.2f  max short %d" % (p, len(ok), len(res), 100 * len(ok) / len(res),
              ("%s n=%d" % (sm[0], sm[1])) if sm else "none", sum(r[1] - r[2][p] for r in bad) / max(1, len(bad)), max([r[1] - r[2][p] for r in bad] or [0])))
