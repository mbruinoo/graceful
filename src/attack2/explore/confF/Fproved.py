# Hand-proved constructions of F(p,q) = {±2,..,±2p} ∪ {±1,±3,..,±(2q-1)} (see REPORT.md).
# Every construction returns a permutation rho of [1, 2(p+q)] (list, rho[i-1] = image of i), or None.
from collections import Counter

def F_target(p, q):
    return Counter([s*2*i for i in range(1, p+1) for s in (1, -1)] + [s*(2*i-1) for i in range(1, q+1) for s in (1, -1)])

def check(rho, p, q):
    N = len(rho)
    return N == 2*(p+q) and sorted(rho) == list(range(1, N+1)) and Counter(r-i-1 for i, r in enumerate(rho)) == F_target(p, q)

# ---------- Folding Lemma and Block Lemma -------------------------------------------------
def unfold(tau, typ):
    """tau: permutation of [1,n] (list); typ[x-1] in 'D','A'.  rho(x)=tau(x) (D) or 2n+1-tau(x) (A)
    for x<=n, and rho(2n+1-x) = 2n+1-rho(x)."""
    n = len(tau); N = 2*n; rho = [0]*(N+1)
    for x in range(1, n+1):
        y = tau[x-1] if typ[x-1] == 'D' else N+1-tau[x-1]
        rho[x] = y; rho[N+1-x] = N+1-y
    return rho[1:]

def from_blocks(blocks, order):
    """blocks: list of (kind, length) in source order, kind in 'D' (reversed) / 'A' (translated);
    order: block indices in target order.  Empty blocks allowed.  Returns (tau, typ)."""
    n = sum(l for _, l in blocks)
    u, s = [], 1
    for _, l in blocks: u.append(s); s += l
    w = [0]*len(blocks); s = 1
    for i in order: w[i] = s; s += blocks[i][1]
    tau, typ = [0]*n, ['']*n
    for i, (k, l) in enumerate(blocks):
        for t in range(l):
            x = u[i]+t
            tau[x-1] = w[i]+t if k == 'A' else w[i]+l-1-t
            typ[x-1] = k
    return tau, typ

# ---------- Family A: odd p = 2k+1, q-1 <= k <= 2q-1  (2q-1 <= p <= 4q-1) ----------------
def fam_A(p, q):
    if p % 2 == 0: return None
    k = (p-1)//2
    if not (q-1 <= k <= 2*q-1): return None
    blocks = [('A', k+1), ('D', 2*q-k-1), ('D', k), ('A', k+1-q)]
    return unfold(*from_blocks(blocks, [1, 2, 0, 3]))

# ---------- Family B: odd p = 2k+1 >= 4q-3, r = k-2q+2 >= 0 ---------------------------------
def fam_B(p, q):
    if p % 2 == 0: return None
    k = (p-1)//2; r = k-2*q+2
    if r < 0: return None
    blocks = [('A', 2*q-1), ('A', r), ('D', 1), ('D', 2*q-2), ('A', r), ('A', q-1)]
    return unfold(*from_blocks(blocks, [1, 2, 3, 4, 0, 5]))

# ---------- Family C: even p = 2h >= 8q-6, r = h-4q+3 >= 0 ----------------------------------
def fam_C(p, q):
    if p % 2 == 1 or p == 0: return None
    h = p//2; r = h-4*q+3
    if r < 0: return None
    blocks = [('D', 2*q-1), ('A', h), ('D', 1), ('D', 2*q-2), ('A', r), ('A', q-1)]
    return unfold(*from_blocks(blocks, [1, 2, 3, 4, 0, 5]))

# ---------- Family D: even p = 2h, 6q-2 <= p <= 8q-8 -----------------------------------------
def fam_D(p, q):
    if p % 2 == 1 or p == 0: return None
    h = p//2
    L = [h, 4*q-h-3, 4*q-h-2, h-2*q+1, h-2*q+2, h-3*q+2]
    if min(L) < 1: return None
    blocks = list(zip("ADDDDA", L))
    return unfold(*from_blocks(blocks, [1, 4, 0, 2, 3, 5]))

# ---------- Family E: even p = 2h, 2q <= p <= (8q-8)/3 ----------------------------------------
def fam_E(p, q):
    if p % 2 == 1 or p == 0: return None
    h = p//2
    L = [4*q-3*h-3, 2*h-2*q+2, 2*q-h-2, 4*h-4*q+3, 4*q-3*h-2, 3*h-3*q+2]
    if min(L) < 1: return None
    blocks = list(zip("ADDADA", L))
    return unfold(*from_blocks(blocks, [2, 4, 3, 0, 1, 5]))

# ---------- earlier proved cases (gadget2/REPORT.md §3), re-implemented ----------------------
def reversal(n): return list(range(n, 0, -1))
def shuffle(b): return [2*x if x <= b else 2*x-2*b-1 for x in range(1, 2*b+1)]   # P_b
def times3(t, extra):                    # x -> 3x mod (3t+1+extra) on [1, 3t+extra]
    N = 3*t+1+extra
    return [(3*x) % N for x in range(1, N)]
def pairs_to_perm(N, pairs):
    r = list(range(1, N+1))
    for a, b in pairs: r[a-1], r[b-1] = b, a
    return r
def old_cases(p, q):
    if p == 0: return reversal(2*q)
    if q == p: return shuffle(2*p)
    if q == p+1: return shuffle(2*p+1)
    if p == 2*q: return times3(2*q, 0)
    if p == 2*q-1: return times3(2*q-1, 1)
    if q == 1 and p % 2 == 0:            # frame + hole, p = 2k+2
        k = (p-2)//2; N = 4*k+6
        pairs = [(1+i, N+1-i) for i in range(1, k+2)]
        pairs += [(k+3+i, 3*k+3-i) for i in range((2*k+1)//2)]
        pairs += [(1, 2*k+3), (3*k+4, 3*k+5)]
        return pairs_to_perm(N, pairs)
    if p == 2*q-2 and q >= 2:            # hole chain: R on [1,2q-2], point 2q-1, R on [2q,6q-4]
        N = 6*q-4; r = [0]*N
        for x in range(1, 2*q-1): r[x-1] = 2*q-1-x
        for x in range(2*q, 6*q-3): r[x-1] = 8*q-4-x
        c = 4*q-2; r[2*q-2] = c; r[c-1] = 2*q-1
        return r
    return None

PROVED = [("A", fam_A), ("B", fam_B), ("C", fam_C), ("D", fam_D), ("E", fam_E), ("old", old_cases)]

def build_proved(p, q):
    for name, f in PROVED:
        r = f(p, q)
        if r is not None: return name, r
    return None, None

if __name__ == "__main__":
    import sys
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    bad = 0; cnt = Counter()
    for p in range(0, N+1):
        for q in range(1, N+1):
            for name, f in PROVED:
                r = f(p, q)
                if r is None: continue
                cnt[name] += 1
                if not check(r, p, q): bad += 1; print("FAIL", name, p, q)
    print("checked", dict(cnt), "failures", bad)
