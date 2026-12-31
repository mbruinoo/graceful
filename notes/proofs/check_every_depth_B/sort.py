"""Lemma 1 of every_depth_B_31dec.md: the sorting process with round numbers, run with small thresholds. Asserts what the proof says about each action."""
import random, math, collections, sys
import numpy as np
Zr = 10**9
class Sort:
    def __init__(s, par, top, sig, z0):                        # par[v] = parent or None (hub); top = list of hubs
        s.n = len(par); s.par = par; s.ch = [[] for _ in par]; s.sig = sig; s.lam = sig**3; s.z0 = z0
        for v, p in enumerate(par):
            if p is not None: s.ch[p].append(v)
        s.r = [1]*s.n; s.order = []; st = list(top)
        while st: v = st.pop(); s.order.append(v); st += s.ch[v]
        s.actions = collections.Counter(); s.log = []
    def places(s):
        pl = {}; fam = collections.defaultdict(list)
        for v in s.order:
            q = () if s.par[v] is None else pl[s.par[v]]; pl[v] = None if q is None or s.r[v] == Zr else q+(s.r[v],)
            if pl[v]: fam[pl[v]].append(v)
        return pl, fam
    def vectors(s, pl):
        V = {}                                                # dict: key -> whole number; key (i, a, b): over the children in round i, sum of V_a V_b
        for v in reversed(s.order):
            if pl[v] is None: continue
            d = {(): 1}
            for c in s.ch[v]:
                if pl[c] is None: continue
                ks = sorted(V[c].items(), key=lambda t: repr(t[0]))
                for a in range(len(ks)):
                    for b in range(a, len(ks)): k = (s.r[c], ks[a][0], ks[b][0]); d[k] = d.get(k, 0)+ks[a][1]*ks[b][1]
            V[v] = d
        return V
    @staticmethod
    def key(p): return p+(math.inf,)                          # children's places before the parent's, round i before round i+1
    def lev(s, F, V):
        ks = sorted({k for v in F for k in V[v]}, key=repr); A = np.array([[V[v].get(k, 0) for k in ks] for v in F], float); A /= np.abs(A).max(0)
        U, w, _ = np.linalg.svd(A, full_matrices=False); U = U[:, w > w[0]*1e-9]; return (U**2).sum(1)
    def ok(s, F, V): return len(F) >= s.z0 and s.lev(F, V).max() <= s.lam/len(F)*(1+1e-9)
    def step(s):
        pl, fam = s.places(); V = s.vectors(pl)
        for p in sorted(fam, key=s.key):
            F = fam[p]
            if s.ok(F, V): continue
            if len(F) < s.z0: out = F; kind = 'Z'
            else:
                kind = 'core'; F = list(F); N0 = len(F); out = []
                while F:
                    h = s.lev(F, V); i = int(h.argmax())
                    if h[i] <= s.sig**2/N0: break
                    out.append(F.pop(i))
            for v in out:
                s.r[v] = Zr if kind == 'Z' or s.r[v] >= 12 else s.r[v]+1;      # 12 rounds: only for these small thresholds
                st = list(s.ch[v])
                while st: w = st.pop(); s.r[w] = 1; st += s.ch[w]
            pl2, fam2 = s.places(); V2 = s.vectors(pl2)
            for q in set(fam) | set(fam2):
                if s.key(q) < s.key(p):                       # places before p only lose nodes, and nobody's V changes
                    assert set(fam2.get(q, [])) <= set(fam.get(q, [])), "an earlier family gained a node"
                    for v in fam2.get(q, []): assert V[v] == V2[v], "V changed in an earlier family"
            for v in fam2.get(p, []): assert V[v] == V2[v]
            s.actions[p] += 1; s.log.append((p, kind, len(out))); return True
        return False
    def run(s, cap=3000):
        while s.step(): assert sum(s.actions.values()) < cap
        pl, fam = s.places(); V = s.vectors(pl); assert all(s.ok(F, V) for F in fam.values()); return pl, fam, V, [v for v in s.order if s.r[v] == Zr and (s.par[v] is None or pl[s.par[v]])]
if __name__ == "__main__":
    import time; t0 = time.time(); R = random.Random(int(sys.argv[1])); tot = collections.Counter(); mxa = 0
    while time.time()-t0 < float(sys.argv[2]):
        D = R.choice([2, 3, 3, 4]); par = [None]*R.randint(15, 60); lay = list(range(len(par))); top = lay[:]
        for d in range(D-1):
            nx = []; bad = R.random() < .5
            for v in lay:
                k = R.choice([0, 1, 1, 2, 3]) if R.random() < .93 or not bad else R.choice([6, 12, 25])
                for _ in range(k): par.append(v); nx.append(len(par)-1)
            if len(par) > 700: break
            lay = nx
        S = Sort(par, top, R.choice([1.6, 2., 2.5, 3.]), R.choice([2, 4, 8])); pl, fam, V, Z = S.run(); k = len(S.log); mxa = max(mxa, k); tot['trees'] += 1; tot['actions'] += k; tot['cores'] += sum(q[1] == 'core' for q in S.log)
        tot['families at the end'] += len(fam); tot['Z'] += len(Z); tot['a family acted on twice or more'] += max(S.actions.values(), default=0) > 1
        tot['an earlier family spoiled by a later action'] += any(S.key(S.log[i+1][0]) < S.key(S.log[i][0]) for i in range(k-1)); mr = max((r for r in S.r if r < Zr), default=0); tot['largest round'] = max(tot['largest round'], mr)
    print("sorting:", dict(tot), "most actions on one tree", mxa)
