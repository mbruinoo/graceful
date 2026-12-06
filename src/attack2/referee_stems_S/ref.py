# Referee S: independent check of the even-J A=4 construction (a4even skeleton + pk tables).
# Written from REPORT text only (does not import resP, pk, construct, treecheck).
import sys
from collections import Counter

def R(a, b, step=1): return list(range(a, b + 1, step))

def Pk_table(k):
    """pairs (hub, leaf) in halved coordinates, written from pk/REPORT.md tables."""
    P = []
    def blk(hs, c): P.extend((h, c - h) for h in hs)
    if k % 4 == 0:
        blk(R(k+1, 3*k//2), 2*k); blk(R(3*k//2+1, 2*k-2), 2*k-1); blk([5*k//2-1], 3*k-2)
        blk(R(5*k//2+1, 3*k-1), 6*k+3); blk([3*k], 6*k+1); blk([2*k+1], 5*k+4)
        blk(R(2*k+4, 5*k//2, 2), 6*k+4); blk(R(2*k+1, 5*k//2-3, 2), 6*k)
    elif k % 12 in (2, 6):
        h0 = (k+3)//3 if k % 12 == 6 else (k+7)//3; x = (h0-3)//4
        blk(R(k+1, 3*k//2), 2*k); blk(R(3*k//2+1, 2*k-2), 2*k-1); blk([5*k//2-1], 3*k-2)
        P.extend((h, 6*k+1-h) for h in R(5*k//2, 3*k) if h not in (3*k-1, 3*k+1-h0))
        P.append((3*k-1, 3*k+2*h0-2)); P.append((3*k+1-h0, 4*k+3-h0)); P.append((2*k+1, 3*k+h0))
        blk(R(2*k+1, 5*k//2-2*x, 2) + R(5*k//2-2*x+1, 5*k//2-2), 6*k)
        blk(R(2*k+4, 5*k//2-2*x-1, 2), 6*k+4)
    elif k % 16 in (1, 9):
        a = (k-9)//4; q = (9*k+3)//4
        P.extend((h, 2*k-h) for h in R(k+1, 2*k-1) if h != (3*k+5)//2)
        P.append((2*k+1, (k-5)//2)); P.append(((3*k+5)//2, (7*k+5)//2))
        blk(R(3*k+1-a, 3*k), 6*k+3); P.append(((5*k+5)//2, 3*k+1))
        P.append((q, (13*k+3)//4)); P.append((q-4, (13*k+7)//4))
        L, Lp = (2*k+6, 2*k+1) if k % 16 == 1 else (2*k+5, 2*k+3)
        P.extend((h, 6*k+5-h) for h in R(L, 3*k-a) if h != (5*k+5)//2 and not (h <= q and (q-h) % 4 == 0))
        P.extend((h, 6*k-3-h) for h in R(Lp, q-8) if (q-h) % 4 == 0)
        if k % 16 == 1: P.append((2*k+3, 4*k))
        else: P.append((2*k+1, 4*k-2))
    else:
        return None
    return P

def Pk_spec(k):
    """P(k) as stated in a4even/REPORT.md"""
    if k % 2 == 0:
        hubs = R(k+1, 2*k-2) + [2*k+1, 2*k+1] + R(2*k+3, 3*k); bad = {3, 2*k-1}
    else:
        hubs = R(k+1, 2*k-1) + [2*k+1, 2*k+1, 2*k+3] + R(2*k+5, 3*k); bad = {1, 2*k-1}
    leaves = R(1, k-1) + [3*k+1] + R(3*k+3, 4*k)
    lens = [l for l in R(1, 2*k) if l not in bad]
    return Counter(hubs), sorted(leaves), sorted(lens)

def check_P(k, P):
    hubs, leaves, lens = Pk_spec(k)
    return (Counter(h for h, f in P) == hubs and sorted(f for h, f in P) == leaves
            and sorted(abs(h - f) for h, f in P) == lens)

def skeleton(J, P):
    """core data per a4even/REPORT.md 'The skeleton' and 'Leaves'. returns list of (u1,b2,u3,b4,[leaves],delta)"""
    k = J // 2
    r = [J-1, 0] + [J - c for c in range(2, J)]
    w = [J-1-c for c in range(J)]
    w[k-2], w[k-1], w[k] = k, k-1, k+1
    L = {}
    add = lambda h, f: L.setdefault(h, []).append(f)
    for h in R(J+1, 2*J-3, 2): add(h, 2*h+2)
    for h in R(2*J+5, 3*J-1, 2): add(h, 2*h-2*J)
    if k % 2 == 0:
        add(2*J, 2*J+3); add(2*J, 2*J+6); add(2*J+2, 3*J+3); add(2*J+2, 4*J); add(2*J-3, 2*J-2)
    else:
        add(2*J, 2*J-2); add(2*J, 2*J+3); add(2*J+2, 3*J+3); add(2*J+2, 4*J); add(2*J+7, 2*J+6)
    for t, tp in P: add(2*t-1, 2*tp-1)
    out = []
    for c in range(J):
        b4 = 2*J + w[c] - c
        out.append((c, J + r[c] - c, J + c, b4, L.get(b4, []), 2*J+1+c))
    return out

def tree_from_core(J, core, M, q=2):
    """Lemma 22.1: labels. top coord u -> m-u, bottom coord -> itself. returns edges list and shape info"""
    m = J * (4 + M); Rr = M - q
    edges = []; stems = []
    for (u1, b2, u3, b4, lv, d) in core:
        path = [0, m-u1, b2, m-u3, b4]
        leaves = list(lv) + [b4 + d + J*t for t in range(Rr)]
        stems.append((path, leaves))
        for i in range(4): edges.append((path[i], path[i+1]))
        for f in leaves: edges.append((b4, f))
    return m, edges, stems

def check_tree(J, M, m, edges):
    """graceful, S(J,4,M) shape, growth placement with centre 0 (Definition before Lemma 5)."""
    verts = set(v for e in edges for v in e)
    if verts != set(range(m+1)) or len(edges) != m: return "labels"
    if sorted(abs(a-b) for a, b in edges) != list(range(1, m+1)): return "lengths"
    adj = {v: [] for v in verts}
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    # shape from adjacency alone: root 0 degree J, each branch: path of 4 edges then hub with M leaves
    if len(adj[0]) != J: return "centre degree"
    seen = {0}
    for v1 in adj[0]:
        prev, cur = 0, v1
        for step in range(3):
            if len(adj[cur]) != 2: return "path degree"
            nxt = [y for y in adj[cur] if y != prev][0]; seen.add(cur); prev, cur = cur, nxt
        hub = cur; seen.add(hub)
        if len(adj[hub]) != M + 1: return "hub degree"
        for f in adj[hub]:
            if f == prev: continue
            if len(adj[f]) != 1: return "leaf degree"
            seen.add(f)
    if seen != verts: return "connectivity"
    # growth: longest first, each edge exactly one foot already used; first edge must contain 0
    es = sorted(edges, key=lambda e: -abs(e[0]-e[1]))
    if 0 not in es[0]: return "centre not on longest"
    used = set(es[0])
    for a, b in es[1:]:
        if (a in used) == (b in used): return "growth"
        used.add(a); used.add(b)
    return "ok"

def check_hyp(J, core):
    """Lemma 22.1 hypotheses directly, q=2, both leaves bottom. T=2J, s=2J, B=4J, K=4J."""
    T = [x for c in core for x in (c[0], c[2])]
    if sorted(T) != R(0, 2*J-1): return "T"
    Bv = [x for c in core for x in [c[1], c[3]] + list(c[4])]
    if sorted(Bv) != R(1, 4*J): return "B"
    if any(len(c[4]) != 2 for c in core): return "q"
    if sorted(abs(c[3]-f) for c in core for f in c[4]) != R(1, 2*J): return "S"
    co = [x for c in core for x in (c[0], c[0]+c[1], c[1]+c[2], c[2]+c[3])]
    if sorted(co) != R(0, 4*J-1): return "K"
    if sorted(c[5] for c in core) != R(2*J+1, 3*J): return "P1"
    if sorted(c[3]+c[5] for c in core) != R(4*J+1, 5*J): return "P2"
    if any(not (c[2] > c[0] and c[3] > c[1]) for c in core): return "O"
    return "ok"

def cls(k):
    return (k % 4 == 0 and k >= 8) or (k % 12 in (2, 6) and k >= 14) or (k % 16 in (1, 9) and k >= 17)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "P":   # pairing check for all class k in range, and formula below the bound
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        bad = []; n = 0
        for k in range(lo, hi+1):
            P = Pk_table(k)
            if P is None: continue
            ok = False
            try: ok = check_P(k, P)
            except Exception: ok = False
            if cls(k):
                n += 1
                if not ok: bad.append(k)
            else:
                print("below-bound k=%d formula %s" % (k, "WORKS" if ok else "fails"))
        print("class values checked", n, "failures", bad[:20])
    elif mode == "T":
        ks = [int(x) for x in sys.argv[2].split(',')]; Ms = [int(x) for x in sys.argv[3].split(',')]
        bad = []; n = 0
        for k in ks:
            J = 2*k; P = Pk_table(k)
            assert check_P(k, P), k
            core = skeleton(J, P)
            h = check_hyp(J, core)
            if h != "ok": bad.append((k, 'hyp', h)); continue
            for M in Ms:
                m, E, _ = tree_from_core(J, core, M)
                r = check_tree(J, M, m, E); n += 1
                if r != "ok": bad.append((k, M, r))
        print("trees checked", n, "bad", bad[:20])
