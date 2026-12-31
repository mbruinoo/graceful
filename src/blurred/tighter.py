"""The numbering of TIGHTER_CONSTANT.md and its bound.   python3 tighter.py   (about a minute)"""
import math, os, random, sys, heapq
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "notes", "proofs", "check_every_B"))
import fill as B

def bound(n, s0=None):
    """the two halves of the theorem for the best s0; h = least with 2h^2 >= n, sigma <= n/(h+1); worst share kappa in [0,1] (both halves grow with kappa)"""
    h = 1
    h = max(1, math.isqrt(n//2)); h += 2*h*h < n
    best = None
    for s in ([s0] if s0 is not None else range(0, h+1)):
        e = parts_bound(n, h, n/(h+1), s, 1.); e = max(e)
        if best is None or e < best[0]: best = (e, s)
        elif s0 is None and s > best[1]+20: break
    return best[0], h, best[1]
def parts_bound(n, h, sig, s0, kap):
    Dm = h+2+s0*(s0+5)/2+1; r = h/(s0+1)
    lo = sig+kap*(Dm+2)/2+5*s0+r+12; hi = max(h+kap*sig/2, sig/2)+s0*(s0+1)/2+kap*(Dm+2)/2+5*s0+3*r+12
    return lo, hi

def merge(M):
    """order of streams with M[j] entries, every prefix within 1 of its share (Tijdeman's chairman rule); integers only"""
    k = len(M); T = sum(M); x = [0]*k; out = []
    if k == 1: return [0]*T
    c = 2*k-2
    for t in range(1, T+1):
        b = None
        for j in range(k):
            u = M[j]*t-T*x[j]                               # T*(share*t - x)
            if M[j] and u*c >= T:                           # eligible: at least 1/(2k-2)
                key = ((c-1)*T-c*u, M[j])                   # smallest (1-1/c-u/T)/share
                if b is None or key[0]*b[1] < b[0]*key[1]: b = (key[0], key[1], j)
        x[b[2]] += 1; out.append(b[2])
        for j in range(k): assert abs(M[j]*t-T*x[j]) < T
    return out

def walk(nodes, adj, r, inside):
    """parents-first order from r with low/high balance: list of (node, parent, side 0 = r's side)"""
    av = ([(r, -1)], []); out = []; bal = 0; kids = {}
    def ch(v, p): return [w for w in adj[v] if w != p and w in inside]
    while av[0] or av[1]:
        want = 0 if bal <= 0 else 1                         # bal = (#side 0) - (#side 1)
        if not av[want]: want = 1-want
        L = av[want]
        # prefer a node with children (kept at the end of the list)
        v, p = L.pop(); out.append((v, p, want)); bal += 1-2*want
        for w in ch(v, p): (av[1-want].append if len(adj[w]) > 1 and ch(w, v) else (lambda q: av[1-want].insert(0, q)))((w, v))
    b = bal; run = lo = hi = 0
    for _, _, s in out: run += 1-2*s; lo = min(lo, run); hi = max(hi, run)
    assert lo >= min(0, b)-2 and hi <= max(0, b)+2, (lo, hi, b)
    return out, b

def number(par, h, s0, check=True):
    n = len(par); inS = B.cut(par, h); S = [v for v in range(n) if inS[v]]; sig = len(S); adj = [[] for _ in range(n)]
    for v in range(1, n): adj[v].append(par[v]); adj[par[v]].append(v)
    comp = [-1]*n; P = []
    for v in range(n):
        if inS[v]: continue
        if v == 0 or inS[par[v]]: comp[v] = len(P); P.append(([v], v, par[v] if v else None))
        else: comp[v] = comp[par[v]]; P[comp[v]][0].append(v)
    for v in range(1, n):
        if inS[v] and not inS[par[v]] and P[comp[par[v]]][2] is None: P[comp[par[v]]] = (P[comp[par[v]]][0], par[v], v)
    num = [None]*n; side = [None]*n; cnt = [0, 0]
    def put(v, s): num[v] = cnt[0] if s == 0 else n-1-cnt[1]; side[v] = s; cnt[s] += 1
    for i, v in enumerate(S): put(v, i & 1)
    big = []; small = [[] for _ in range(s0+1)]
    for nodes, r, c in P:
        w, b = walk(nodes, adj, r, set(nodes) if len(nodes) > 1 else {r})
        # beta = (#low - #high) when the contact is early, i.e. on the side opposite to its cut node
        beta = b if side[c] == 1 else -b
        (small[len(nodes)] if len(nodes) <= s0 else big).append((w, beta, side[c]))
    def pairs(L):
        A = [p for p in L if p[1] >= 0]; C = [p for p in L if p[1] < 0]; out = [A[i:i+2] for i in range(0, len(A)-1, 2)]+[C[i:i+2] for i in range(0, len(C)-1, 2)]
        rest = ([A[-1]] if len(A) & 1 else [])+([C[-1]] if len(C) & 1 else []); return out, rest
    def stream(L, size):
        """order the pairs, choose early/late; returns node list (node, side) in order"""
        pr, rest = pairs(L); units = [(p, 1) for p in pr]+([(rest, 0)] if rest else []); out = []; D = 0
        w = [sum(len(q[0]) for q in u[0]) for u in units]; tot = sum(w); k = len(units); order = []
        up = [i for i in range(k) if w[i]*k >= tot]; dn = [i for i in range(k) if w[i]*k < tot]; run = 0
        for i in range(k):
            pick = up if (run*k <= i*tot and up) or not dn else dn
            j = pick.pop(); order.append(j); run += w[j]
        for j in order:
            u, paired = units[j]
            if paired:
                a, b = u; best = None
                for f, g in ((a, b), (b, a)):               # f first, then g; f early or late, g the other way
                    for e in (1, -1):
                        m1, m2 = D+e*f[1], D+e*(f[1]-g[1]); key = (max(abs(m1), abs(m2)) > size, abs(m2))
                        if best is None or key < best[0]: best = (key, f, g, e, m2)
                _, f, g, e, D = best; todo = [(f, e), (g, -e)]
            else:
                todo = []
                for f in u: e = -1 if D*f[1] > 0 else 1; D += e*f[1]; todo.append((f, e))
            assert abs(D) <= size
            for (wk, beta, cs), e in todo:
                rs = 1-cs if e == 1 else cs                  # early: opposite side to the cut node
                out += [(v, rs if s == 0 else 1-rs) for v, p, s in wk]
        return out
    st = [stream(small[s], s) for s in range(1, s0+1)]+[stream(big, h)]; it = [iter(x) for x in st]; Dm = 0
    for j in merge([len(x) for x in st]): v, s = next(it[j]); put(v, s); Dm = max(Dm, abs(cnt[0]-cnt[1]))
    assert sorted(num) == list(range(n)) and Dm <= h+2+s0*(s0+5)/2+1
    lo, hi = B.errors(par, num); kap = len(P)/max(1, n-sig); L, H = parts_bound(n, h, sig, s0, kap)
    assert -lo <= L and hi <= H, (lo, hi, L, H)
    return num, max(-lo, hi), max(L, H), sig, kap

def families(n, rnd):
    r = math.isqrt(n); yield "star", [-1]+[0]*(n-1); yield "path", [-1]+list(range(n-1)); yield "random", [-1]+[rnd.randrange(v) for v in range(1, n)]
    yield "sqrt stars", [-1]+[0 if (v-1) % r == 0 else v-1-(v-1) % r+0 for v in range(1, n)]
    p = [-1]                                                 # stars of r nodes at a root, mixed with single leaves
    while len(p) < n:
        p.append(0); c = len(p)-1
        while len(p) < n and len(p)-c < r//2: p.append(c)
        while len(p) < n and rnd.random() < .95: p.append(0)
    yield "stars and leaves", p
    m = max(2, r); yield "caterpillar", [-1]+[v-1 if v < m else (v*7) % m for v in range(1, n)]
    yield "legs of 3", [-1]+[0 if v % 3 == 1 else v-1 for v in range(1, n)]
    yield "recent", [-1]+[rnd.randrange(max(0, v-3), v) for v in range(1, n)]

def rooted(n):
    """all rooted trees on n nodes as parent lists (level sequences of Beyer and Hedetniemi)"""
    L = list(range(n))
    while True:
        p = [-1]; last = {0: 0}
        for i in range(1, n): p.append(last[L[i]-1]); last[L[i]] = i
        yield p
        k = max((i for i in range(n) if L[i] > 1), default=None)
        if k is None: return
        q = max(i for i in range(k) if L[i] == L[k]-1)
        for i in range(k, n): L[i] = L[i-(k-q)]

if __name__ == "__main__":
    rnd = random.Random(3)
    print("proved bound (best s0) against 4 sqrt n and sqrt(10n)+3:")
    for n in (100, 1000, 3000, 10**4, 10**5, 10**6, 10**8, 10**10):
        b, h, s = bound(n); print(f"  n={n:12d} h={h:6d} s0={s:3d} bound {b:9.0f} = {b/n**.5:.2f} sqrt n   4sqrt n {4*n**.5:9.0f}   sqrt(10n)+3 {(10*n)**.5+3:9.0f}")
    closed = lambda n: 1.25*(2*n)**.5+3*n**(1/3)+8*n**(1/6)+20
    old = lambda n: (10*n)**.5+3
    N = list(range(3, 40001))+[int(1.01**k) for k in range(1066, 4000)]
    last = max(n for n in N if bound(n)[0] >= old(n)); last4 = max(n for n in N if bound(n)[0] >= 4*n**.5)
    print(f"for all n from 3 to 40,000 and then in steps of 1% to 10^17: the bound is below 1.25 sqrt(2n)+3n^(1/3)+8n^(1/6)+20: {all(bound(n)[0] <= closed(n) for n in N)}; it is below sqrt(10n)+3 for every n > {last}, below 4 sqrt n for every n > {last4}")
    c = 0
    for n in list(range(3, 60))+[200, 500]:
        for _ in range(12):
            for name, p in families(n, rnd):
                h = rnd.randint(1, max(1, n//2)); 
                if h >= n or not any(B.cut(p, h)): continue
                number(p, h, rnd.randint(0, min(h, 6))); c += 1
    print(f"{c} numberings of small trees (3 to 500 nodes), random h and s0: both halves of the bound hold")
    t = c = 0
    for n in range(3, 12):
        for p in rooted(n):
            t += 1
            for h in range(1, n):
                if any(B.cut(p, h)):
                    for s in range(0, min(h, 3)+1): number(p, h, s); c += 1
    print(f"all {t} rooted trees on 3 to 11 nodes, every h, s0 = 0..3: {c} numberings, both halves hold")
    for n in (10**3, 10**4, 10**5):
        b, h, s = bound(n)
        for name, p in families(n, rnd):
            _, e, own, sig, kap = number(p, h, s); print(f"  n={n:7d} {name:17s} error {e:5d} = {e/n**.5:.2f} sqrt n; its own bound {own:6.0f}; cut nodes {sig}, pieces per node {kap:.2f}", flush=True)
