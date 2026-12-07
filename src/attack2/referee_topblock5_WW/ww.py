"""Referee WW, topblock5.  Own checker (from the definition), own families H_2/H_5/H_8 (from the
topblock4 / referee AA texts), own merge (L2 as stated), own recursion and closure arithmetic.
Imports nothing from the helper; reads bases5.json only as data.
usage: python3 ww.py [K]"""
import sys, json, os
sys.dont_write_bytecode = True
sys.setrecursionlimit(100000)

BASES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    '..', 'explore', 'topblock5', 'bases5.json')))

def valid(m, legs):
    """definition: k pairs (inner u, outer v); {u,v} over all legs = m+1..m+2k once each;
    {u, d=|u-v|} = m+1..m+2k once each; d < u."""
    k = len(legs)
    want = list(range(m + 1, m + 2 * k + 1))
    labs = [u for u, v in legs] + [v for u, v in legs]
    nums = [u for u, v in legs] + [abs(u - v) for u, v in legs]
    if sorted(labs) != want or sorted(nums) != want:
        return False
    return all(abs(u - v) < u for u, v in legs)

def equations(legs):
    res = []
    for u, v in legs:
        d = abs(u - v)
        res.append((v, d, u) if v < u else (u, d, v))   # a + b = c
    for a, b, c in res:
        assert a + b == c
    return res

def split_ok(legs, T):
    return all((a > T) + (b > T) == (c > T) for a, b, c in equations(legs))

def lift(legs, T, delta):
    f = lambda z: z + delta if z > T else z
    return [(f(u), f(v)) for u, v in legs]

def merge(B, T, topB, H, S):
    # L2: shift B above T by S - T; shift H above S by t_B = topB - T
    return lift(B, T, S - T) + lift(H, S, topB - T)

def cycles_to_legs(edges):
    """edges (p, q, kind): '+' sum edge with inner p+q; '-' difference edge oriented p -> q
    (outer p, x = q, inner p - q).  Each vertex degree 2.  Walk each cycle: leg = (edge inner, current vertex)."""
    adj = {}
    for i, (p, q, kd) in enumerate(edges):
        adj.setdefault(p, []).append(i); adj.setdefault(q, []).append(i)
    assert all(len(x) == 2 for x in adj.values()), "degree"
    used = set(); legs = []
    order = [i for i, e in enumerate(edges) if e[2] == '-'] + list(range(len(edges)))
    for i0 in order:
        if i0 in used: continue
        p, q, kd = edges[i0]
        cur, i = p, i0
        while i not in used:
            used.add(i)
            a, b, kd = edges[i]
            nxt = b if a == cur else a
            if kd == '+':
                legs.append((cur + nxt, cur))
            else:
                assert (cur, nxt) == (a, b), "difference edge walked backwards"
                legs.append((cur - nxt, cur))
            cur = nxt
            nx = [j for j in adj[cur] if j not in used]
            if not nx: break
            i = nx[0]
    return legs

def H2(T):
    X = lambda j: T + j; Y = lambda j: 2 * T + 2 + j
    L = [(X(j) + Y(j), X(j)) for j in range(1, T + 2)]
    L += [(Y(j) + X(j + 1), Y(j)) for j in range(1, T + 1)]
    L.append((2 * T + 2, Y(T + 1)))
    return L

def H5(T):
    n = T; lo = lambda v: n + v; hi = lambda j: 3 * n + 5 + j
    E = []
    for j in range(2, n + 1):
        E += [(lo(j), hi(j), '+'), (lo(j + 3), hi(j), '+')]
    E += [(lo(2), hi(1), '+'), (lo(4), hi(1), '+'),
          (lo(n + 1), hi(n + 1), '+'), (lo(n + 2), hi(n + 2), '+'), (lo(n + 3), hi(n + 2), '+'),
          (lo(1), lo(3), '+'), (hi(n + 1), lo(1), '-')]
    return lift(cycles_to_legs(E), 2 * n + 4, -n)

def H8(T):
    X = lambda v: T + v; Y = lambda i: 2 * T + 9 + i
    E = []
    for i in range(1, T):
        E += [(Y(i), X(i + 2), '+'), (Y(i), X(i + 7), '+')]
    E += [(2*T+3, T+1, '-'), (T+1, T+6, '+'),
          (T+3, 2*T+8, '+'), (2*T+8, T+4, '+'), (T+5, 2*T+9, '+'), (2*T+9, T+7, '+'),
          (2*T+2, 3*T+9, '+'), (3*T+9, 2*T+4, '+'), (2*T+5, 3*T+10, '+'), (3*T+10, 2*T+6, '+')]
    return cycles_to_legs(E)

FAM = {2: H2, 5: H5, 8: H8}

def check_families(Tmax):
    for T in range(1, Tmax + 1):
        for c, f in FAM.items():
            L = f(T)
            assert len(L) == 2 * T + c and valid(T, L) and split_ok(L, 2 * T + c - 1), (c, T)

memo = {}
def block(m, e, T):
    """class-e block at offset m with split T: stored, else one merge from the partner class."""
    key = (m, e, T)
    if key in memo: return memo[key]
    st = BASES[f"{m}:{e}"]
    if str(T) in st:
        L = [tuple(x) for x in st[str(T)]]
    else:
        p = 2 - e
        cands = [(s, (T - s - p) // 3) for s in (1, 4, 7) if (T - s - p) % 3 == 0 and ((T - s - p) // 3 - (-p)) % 3 == 0]
        assert len(cands) == 1, (key, cands)
        s, Ts = cands[0]
        assert Ts < T
        B = block(m, p, Ts)
        L = merge(B, Ts, 2 * Ts + p, FAM[s + 1](Ts), 2 * Ts + s)
    memo[key] = L
    return L

def classes_for_k(m, k):
    return [e for e in (1, -1, 3) if (k + (m - e) // 2) % 3 == (-e) % 3]

if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    check_families(int(sys.argv[2]) if len(sys.argv) > 2 else 400)
    print("families H2,H5,H8 valid with split 2T+c-1 at offset T for T = 1..", sys.argv[2] if len(sys.argv) > 2 else 400)
    for m in (3, 5):
        # stored blocks
        nst = 0
        for e in (1, -1, 3):
            for Ts, L in BASES[f"{m}:{e}"].items():
                T = int(Ts); L = [tuple(x) for x in L]; top = m + 2 * len(L)
                assert valid(m, L) and split_ok(L, T) and top - 2 * T == e and T % 3 == (-e) % 3, (m, e, T)
                nst += 1
        for ks, L in BASES[f"{m}:direct"].items():
            L = [tuple(x) for x in L]
            assert len(L) == int(ks) and valid(m, L), (m, ks)
            nst += 1
        print(f"m={m}: {nst} stored blocks valid (class blocks: right split, excess, residue)")
        # closure ranges
        Lmin = {e: min(map(int, BASES[f"{m}:{e}"])) for e in (1, -1, 3)}
        for e in (1, -1, 3):
            p = 2 - e; hi = 3 * Lmin[p] + p - 2
            need = [T for T in range(Lmin[e], hi + 1) if T % 3 == (-e) % 3]
            have = sorted(map(int, BASES[f"{m}:{e}"]))
            print(f"  e={e:2d}: L_e={Lmin[e]}, need [{Lmin[e]},{hi}] -> missing {[T for T in need if T not in have]}; stored {have[0]}..{have[-1]} ({len(have)})")
        # coverage in k
        uncovered = []
        for k in range(2 * m + 1, 400):
            (e,) = classes_for_k(m, k)
            T = k + (m - e) // 2
            if T < Lmin[e]: uncovered.append(k)
        direct = sorted(map(int, BASES[f"{m}:direct"]))
        print(f"  k not reached by classes (k<400): {uncovered}; direct: {direct}; equal: {uncovered == direct}")
        # rebuild
        bad = []
        for k in range(2 * m + 1, K + 1):
            if str(k) in BASES[f"{m}:direct"]:
                L = [tuple(x) for x in BASES[f"{m}:direct"][str(k)]]; ok = len(L) == k and valid(m, L)
            else:
                (e,) = classes_for_k(m, k); T = k + (m - e) // 2
                L = block(m, e, T)
                ok = len(L) == k and valid(m, L) and split_ok(L, T) and m + 2 * k - 2 * T == e
            if not ok: bad.append(k)
        print(f"  rebuild k={2*m+1}..{K}: {'all valid' if not bad else 'FAIL ' + str(bad[:20])}", flush=True)
