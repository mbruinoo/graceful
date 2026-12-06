# Referee AA: general-A tests of the Deal Lemma U.3 (random non-block deals, top hubs, opposite leaves),
# of row insertion U.1 at every seam of many placements, and of the seams claimed in U.2.
import sys, os, json, random
from collections import Counter
from ref import EX, core228, even_core

def load(f):
    out = []
    for l in open(os.path.join(EX, f)):
        d = json.loads(l)
        out.append((d['J'], d['A'], d['q'], [(tuple(c[0]), [(bool(a), x) for a, x in c[1]], c[2]) for c in d['core']]))
    return out

def params(A, J, q, core):
    top_path = sum(1 for k in range(1, A + 1) if k % 2 == 1) * J
    hub_top = A % 2 == 1
    opp = sum(1 for st in core for same, x in st[1] if not same)
    same = J * q - opp
    T = top_path + (same if hub_top else opp)
    B = J * (A + q) - T
    beta = T - 1 if hub_top else B
    return T, B, same, beta, hub_top

def shifts(A, J, q, core):
    T, B, s, beta, _ = params(A, J, q, core)
    return [st[0][-1] - (beta - s) for st in core]

def build(A, J, q, core, deal):
    """deal: list of (hub index, pi). Returns lab, edges, m, root, hubs."""
    T, B, s, beta, hub_top = params(A, J, q, core)
    D = len(deal); m = J * (A + q) + D
    lab = {0: 0}; edges = []; n = [0]
    def new(coord, top):
        n[0] += 1; lab[n[0]] = m - coord if top else coord; return n[0]
    hubs = []
    for cs, lv, d in core:
        prev = 0
        for k, c in enumerate(cs, 1):
            v = new(c, k % 2 == 1); edges.append((prev, v)); prev = v
        for same, x in lv:
            edges.append((prev, new(x, hub_top if same else not hub_top)))
        hubs.append(prev)
    for i, pi in deal:
        edges.append((hubs[i], new(beta + pi, hub_top)))
    return lab, edges, m

def check_generic(lab, edges, m):
    n = m + 1
    if len(lab) != n or len(edges) != m: return 'count'
    if sorted(lab.values()) != list(range(n)): return 'labels'
    L = [abs(lab[a] - lab[b]) for a, b in edges]
    if sorted(L) != list(range(1, m + 1)): return 'lengths'
    order = sorted(range(m), key=lambda e: -L[e])
    a, b = edges[order[0]]; have = {a, b}
    for e in order[1:]:
        a, b = edges[e]
        if (a in have) == (b in have): return 'growth'
        have.add(a); have.add(b)
    return 'ok'

def shape(lab, edges, A, J):
    adj = {}
    for a, b in edges: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    root = [v for v in lab if lab[v] == 0][0]
    if len(adj[root]) != J: return None
    sizes = []
    for v in adj[root]:
        prev, cur = root, v
        for _ in range(A - 1):
            nb = [x for x in adj[cur] if x != prev]
            if len(nb) != 1: return None
            prev, cur = cur, nb[0]
        lv = [x for x in adj[cur] if x != prev]
        if any(len(adj[x]) != 1 for x in lv): return None
        sizes.append(len(lv))
    return sorted(sizes)

def base_perm(A, J, q, core, R):
    """(P) of Lemma 22.1 as a list of (hub, sigma, pi) for R rows."""
    T, B, s, beta, _ = params(A, J, q, core)
    out = []
    for t in range(R):
        for i, (cs, lv, d) in enumerate(core):
            out.append((i, d - s + J * t, cs[-1] + d - beta + J * t))
    return out

def mix(A, J, q, core, R, rnd, steps):
    """random walk on deals: start from R rows of (P); a move re-assigns two dealt leaves to other hubs of the
    right shift after swapping their pi; keeps sigma, pi bijective; the d-vector changes freely."""
    sh = shifts(A, J, q, core); byshift = {}
    for i, t in enumerate(sh): byshift.setdefault(t, []).append(i)
    deal = base_perm(A, J, q, core, R)
    D = len(deal)
    for _ in range(steps):
        x, y = rnd.sample(range(D), 2)
        (i1, s1, p1), (i2, s2, p2) = deal[x], deal[y]
        v1, v2 = p2 - s1, p1 - s2
        if v1 in byshift and v2 in byshift:
            deal[x] = (rnd.choice(byshift[v1]), s1, p2); deal[y] = (rnd.choice(byshift[v2]), s2, p1)
    return deal

def seams(lab, edges, m):
    L = [abs(lab[a] - lab[b]) for a, b in edges]
    out = []
    for p in range(0, m + 1):
        cross = [min(lab[a], lab[b]) <= p < max(lab[a], lab[b]) for a, b in edges]
        lc = [l for l, c in zip(L, cross) if c]; ln = [l for l, c in zip(L, cross) if not c]
        if lc and (not ln or min(lc) > max(ln)):
            tau = max(ln) if ln else 0
            if not ln or tau == len(ln):    # crossing <=> length > tau with lengths 1..tau not crossing
                out.append((p, tau))
    return out

if __name__ == '__main__':
    what = sys.argv[1]; rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    stat = Counter()
    if what == 'u3':
        cores = load('stems3/certs_A3.jsonl') + load('stems3/certs_A3q1.jsonl') + load('stems3/certs_A4.jsonl')
        cores += [(J, 4, 2, [((s[0], s[1], s[2], s[3]), s[4], None) for s in core228(J)]) for J in (5, 7, 9, 11, 21)]
        cores += [(J, 4, 2, [((s[0], s[1], s[2], s[3]), s[4], None) for s in even_core(J)[0]]) for J in (8, 14, 16, 30)]
        for J, A, q, core in cores:
            if core[0][2] is None:   # no delta stored: only random deals from a full row W (shifts are a DM)
                if (J, A) in [(J, 4)]:
                    pass
            for trial in range(6):
                if core[0][2] is None:
                    # one full-row DM from the shifts themselves via the (P)-free route: use the identity-like
                    # base from ref (reversal for odd, Q_k for even), then mix
                    from ref import rev, Qrow, shifts as sh4
                    sh = sh4([(c[0][0], c[0][1], c[0][2], c[0][3], c[1]) for c in core])
                    row = rev(J) if J % 2 else Qrow(J // 2)
                    inv = {t: i for i, t in enumerate(sh)}
                    R = rnd.randint(1, 3)
                    deal = [(inv[v], sg + J * t, pi + J * t) for t in range(R) for v, sg, pi in row]
                    byshift = {t: [i] for t, i in inv.items()}
                    D = len(deal)
                    for _ in range(40 * D):
                        x, y = rnd.sample(range(D), 2)
                        (i1, s1, p1), (i2, s2, p2) = deal[x], deal[y]
                        if p2 - s1 in byshift and p1 - s2 in byshift:
                            deal[x] = (inv[p2 - s1], s1, p2); deal[y] = (inv[p1 - s2], s2, p1)
                else:
                    R = rnd.randint(0, 3)
                    deal = mix(A, J, q, core, R, rnd, 40 * R * J)
                d = Counter(i for i, _, _ in deal)
                lab, edges, m = build(A, J, q, core, [(i, pi) for i, _, pi in deal])
                res = check_generic(lab, edges, m)
                sz = shape(lab, edges, A, J)
                want = sorted(q + d[i] for i in range(J))
                ok = res == 'ok' and sz == want
                nonuniform = len(set(d[i] for i in range(J))) > 1
                stat['U3', 'A=%d' % A, 'nonuniform d' if nonuniform else 'uniform d', 'ok' if ok else (res, sz == want)] += 1
        for k_, v in sorted(stat.items(), key=str): print(k_, v)
    if what == 'u12':
        # U.2 seams on 22.8 / skeleton placements with random mixed deals; then U.1 at every seam found.
        from ref import rev, Qrow, shifts as sh4, core_params
        for J in (5, 7, 9, 8, 14):
            core = core228(J) if J % 2 else even_core(J)[0]
            sh = sh4(core); T, B, s = core_params(core); inv = {t: i for i, t in enumerate(sh)}
            for trial in range(20):
                row = rev(J) if J % 2 else Qrow(J // 2); R = rnd.randint(1, 3)
                deal = [(inv[v], sg + J * t, pi + J * t) for t in range(R) for v, sg, pi in row]
                D = len(deal)
                for _ in range(10 * D):
                    x, y = rnd.sample(range(D), 2)
                    (i1, s1, p1), (i2, s2, p2) = deal[x], deal[y]
                    if p2 - s1 in inv and p1 - s2 in inv:
                        deal[x] = (inv[p2 - s1], s1, p2); deal[y] = (inv[p1 - s2], s2, p1)
                A4core = [((c[0], c[1], c[2], c[3]), c[4], None) for c in core]
                lab, edges, m = build(4, J, 2, A4core, [(i, pi) for i, _, pi in deal])
                assert check_generic(lab, edges, m) == 'ok'
                rho = {sg: pi for _, sg, pi in deal}
                claimed = [(B + j, s + j) for j in range(0, D + 1) if set(rho[x] for x in range(1, j + 1)) == set(range(1, j + 1))]
                found = set(seams(lab, edges, m))
                stat['U2 claimed seams', 'present' if all(c in found for c in claimed) else 'MISSING'] += 1
                # U.1 at every seam, with every small DM on eligible vertices
                adj = {}
                for a, b in edges: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
                par = {0: None}; st = [0]
                while st:
                    v = st.pop()
                    for x in adj[v]:
                        if x not in par: par[x] = v; st.append(x)
                for p, tau in found:
                    c = p - tau
                    elig = {}
                    for v in lab:
                        if v != 0 and lab[v] <= p and lab[par[v]] > p:
                            elig.setdefault(lab[v] - c, []).append(v)
                    if not elig: stat['U1 seam without eligible vertex'] += 1; continue
                    for _ in range(3):
                        kk = rnd.randint(1, 5)
                        perm = list(range(1, kk + 1)); rnd.shuffle(perm)
                        vals = [perm[i] - (i + 1) for i in range(kk)]
                        if not all(v in elig for v in vals): continue
                        lab2 = {v: (x + kk if x > p else x) for v, x in lab.items()}
                        edges2 = list(edges); nid = max(lab) + 1
                        for i in range(kk):
                            b = rnd.choice(elig[vals[i]])
                            lab2[nid] = p + perm[i]; edges2.append((b, nid)); nid += 1
                        r = check_generic(lab2, edges2, m + kk)
                        f2 = set(seams(lab2, edges2, m + kk))
                        sok = (p, tau) in f2 and (p + kk, tau + kk) in f2
                        stat['U1', r, 'seams kept' if sok else 'SEAM LOST'] += 1
        for k_, v in sorted(stat.items(), key=str): print(k_, v)
