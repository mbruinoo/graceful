# ee_a3.py -- referee EE: re-check the stored A = 3 cores of a3bool (certs_hook.jsonl, certs_u0.jsonl)
# from Lemma 22.1 (hypotheses written out here) and build the placements of S(J,3,M) for M = 2..60,
# checked against the tree definition (ee_lib.check_tree).  Also checks the §3.1/§3.2 claims on them.
import json, sys
from collections import Counter
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from ee_lib import check_tree

D3 = '/home/user/graceful/src/attack2/explore/a3bool/'

def parse(d):
    st = []
    for path, leaves, delta in d['core']:
        st.append(dict(c=list(path), leaves=[(bool(a), x) for a, x in leaves], delta=delta))
    return st

def hyp(J, A, q, st):
    """Lemma 22.1 hypotheses. Side of c_k: top if k odd.  Returns (True, info) or (False, reason)."""
    side = lambda k: 'T' if k % 2 else 'B'
    hubside = side(A)
    if any(len(x['c']) != A or len(x['leaves']) != q for x in st) or len(st) != J: return False, "shape"
    s = sum(1 for x in st for a, _ in x['leaves'] if a)
    tops, bots = [], []
    for x in st:
        for k in range(1, A + 1): (tops if side(k) == 'T' else bots).append(x['c'][k - 1])
        for a, f in x['leaves']:
            fs = hubside if a else ('B' if hubside == 'T' else 'T')
            (tops if fs == 'T' else bots).append(f)
    T = len(tops); B = J * (A + q) - T; K = J * (A + q) - s
    if sorted(tops) != list(range(T)): return False, "T"
    if sorted(bots) != list(range(1, B + 1)): return False, "B"
    if sorted(abs(x['c'][-1] - f) for x in st for a, f in x['leaves'] if a) != list(range(1, s + 1)): return False, "S"
    co = []
    for x in st:
        c = [0] + x['c']
        co += [c[k - 1] + c[k] for k in range(1, A + 1)]
        co += [c[A] + f for a, f in x['leaves'] if not a]
    if sorted(co) != list(range(K)): return False, "K"
    if sorted(x['delta'] for x in st) != list(range(s + 1, s + J + 1)): return False, "P1"
    nxt = list(range(T, T + J)) if hubside == 'T' else list(range(B + 1, B + J + 1))
    if sorted(x['c'][-1] + x['delta'] for x in st) != nxt: return False, "P2"
    for x in st:
        c = [0] + x['c']
        if any(not c[k] > c[k - 2] for k in range(3, A + 1)): return False, "O-path"
        if any(not f > c[A - 1] for a, f in x['leaves'] if not a): return False, "O-leaf"
    return True, dict(T=T, B=B, s=s, K=K)

def place(J, A, q, st, info, M):
    """Lemma 22.1 placement for M >= q: coordinates -> labels."""
    m = J * (A + M); R = M - q
    side = lambda k: 'T' if k % 2 else 'B'
    lab = lambda sd, u: m - u if sd == 'T' else u
    hubside = side(A); opp = 'B' if hubside == 'T' else 'T'
    edges = []
    for x in st:
        c = [0] + x['c']
        labs = [0] + [lab(side(k), c[k]) for k in range(1, A + 1)]
        edges += [(labs[k - 1], labs[k]) for k in range(1, A + 1)]
        hub = labs[A]
        for a, f in x['leaves']: edges.append((hub, lab(hubside if a else opp, f)))
        for t in range(R): edges.append((hub, lab(hubside, c[A] + x['delta'] + J * t)))
    return edges

# --- Theorem 20.8 Families 3 and 4, written from the README tables (hub -> first leaves, slot e)
def fam3(J):
    s = (J - 3) // 4; k = 2 * s + 1; assert J == 2 * k + 1
    e = {}
    for h in range(k + 1, 2 * k + 2): e[h] = 4 * k + 3 - h
    for h in range(2 * k + 2, 3 * k + 2): e[h] = 6 * k + 4 - h
    f = {h: [] for h in e}
    for j in range(1, s + 2): f[k + j].append(k - j)            # A: hubs [k+1,k+s+1] -> leaves [s,2s], lengths 2j
    f[k + s + 2].append(3 * k + s + 3)                           # B
    for j in range(1, s): f[k + s + 2 + j].append(s - j)         # C: hubs [k+s+3,2k] -> [1,s-1]
    f[2 * k + 2] += [k, 4 * k + 2]                               # D
    for j in range(1, s): f[2 * k + 2 + j].append(4 * k + 2 - j) # E: hubs [2k+3,2k+s+1] -> [3k+s+4,4k+1]
    f[2 * k + s + 2].append(3 * k + s + 2)                       # F
    for j in range(1, s + 1): f[2 * k + s + 2 + j].append(3 * k + s + 2 - j)  # G: [2k+s+3,3k+1] -> [3k+2,3k+s+1]
    return e, f

def fam4(J):
    r = (J - 2) // 4; k = 2 * r + 1; assert J == 2 * k and r >= 2
    e = {k - 1: 2 * k + 2}
    for i, h in enumerate(range(k + 1, k + r)): e[h] = 3 * k + 1 - i       # [k+1,k+r-1] -> [3k+3-r,3k+1], d even decreasing
    for i, h in enumerate(range(k + r, 2 * k - 1)): e[h] = 2 * k + r + 2 - i  # -> [2k+3, 2k+r+2]
    e[2 * k] = 2 * k + 1
    for i, h in enumerate(range(2 * k + 1, 2 * k + r)): e[h] = 4 * k - i    # -> [4k+2-r, 4k]
    e[2 * k + r] = 2 * k + r + 3
    for i, h in enumerate(range(2 * k + r + 1, 3 * k + 1)): e[h] = 4 * k + 1 - r - i  # -> [3k+2, 4k+1-r]
    f = {h: [] for h in e}
    f[k - 1].append(k - 2)
    for j, h in enumerate(range(k + 1, k + r)): f[h].append(k - 3 - j)
    f[k + r].append(3 * k + r)
    for j, h in enumerate(range(k + r + 1, 2 * k - 1)): f[h].append(r - 1 - j)
    f[2 * k + 1] += [2 * k - 1, 4 * k - 1]
    for j, h in enumerate(range(2 * k + 2, 2 * k + r + 1)): f[h].append(4 * k - 2 - j)
    for j, h in enumerate(range(2 * k + r + 1, 3 * k - 1)): f[h].append(3 * k + r - 1 - j)
    f[3 * k - 1].append(k); f[3 * k].append(4 * k)
    return e, f

def check_A2_top(J, e, f, hooked):
    H = sorted(e)
    ok = len(H) == J and all(1 <= h <= 2 * J for h in H)
    ok &= sorted(e.values()) == list(range(J + 1, 2 * J + 1))
    ok &= sorted(e[h] - h for h in H) == list(range(1, J + 1))
    leaves = sorted(x for h in H for x in f[h])
    ok &= leaves == sorted(set(range(1, 2 * J + 1)) - set(H))
    ok &= sorted(abs(x - h) for h in H for x in f[h]) == list(range(1, J + 1))
    if hooked: ok &= (f[J] == [] and len(f[J + 1]) == 2 and e[J] == J + 1 and e[J + 1] == 2 * J)
    return ok

if __name__ == '__main__':
    Ms = range(2, 61)
    tot = Counter()
    for fn in ['certs_hook.jsonl', 'certs_u0.jsonl']:
        for line in open(D3 + fn):
            d = json.loads(line); J, A, q = d['J'], d['A'], d['q']; st = parse(d)
            ok, info = hyp(J, A, q, st)
            if not ok: print(fn, J, "HYPOTHESIS FAILS", info); tot['hypfail'] += 1; continue
            bad = []
            for M in Ms:
                r = check_tree(J, A, [M] * J, place(J, A, q, st, info, M))
                if r is not True: bad.append((M, r))
            tot['trees'] += len(Ms) - len(bad); tot['treefail'] += len(bad)
            # §3.1 structure: u1 = [0,J-1]; shifted top = generalised A=2 top
            u1 = sorted(x['c'][0] for x in st)
            Hs = {x['c'][2] - (J - 1): x for x in st}
            e = {h: h + x['delta'] - J for h, x in Hs.items()}
            f = {h: [y - (J - 1) for a, y in x['leaves'] if a] for h, x in Hs.items()}
            topok = u1 == list(range(J)) and check_A2_top(J, e, f, False)
            t = {h: len(v) for h, v in f.items()}
            Delta = sum(h for h in t if t[h] == 2) - sum(h for h in t if t[h] == 0)
            par = (Delta - J * (J - 1) // 2) % 2 == 0
            extra = ""
            if fn == 'certs_hook.jsonl':
                E, F = fam3(J) if J % 4 == 3 else fam4(J)
                assert check_A2_top(J, E, F, True), ("my family table", J)
                same = E == e and {h: sorted(v) for h, v in F.items()} == {h: sorted(v) for h, v in f.items()}
                sb = sum(x['c'][1] for x in st)
                extra = "top==Family%d:%s  Σb_2=%d (J²+1=%d)" % (3 if J % 4 == 3 else 4, same, sb, J * J + 1)
            else:
                n2 = sorted(h for h in t if t[h] == 2); n0 = sorted(h for h in t if t[h] == 0)
                extra = "t=2 hubs %s, t=0 hubs %s" % (n2, n0)
            print("%s J=%d: hypotheses OK (T=%d,B=%d,s=%d,K=%d); trees M=2..60 fail %d; u1=[0,J-1] & A2-top %s; parity %s; %s"
                  % (fn, J, info['T'], info['B'], info['s'], info['K'], len(bad), topok, par, extra))
            sys.stdout.flush()
    print(dict(tot))
