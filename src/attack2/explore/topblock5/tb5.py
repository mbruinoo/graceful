"""topblock5: the class recursion of topblock4 (L2 merge, L4 classes) for a fixed odd offset m,
self-contained (imports nothing from other folders).

Block: list of legs (u, v), u = inner label, v = outer label, x = |u - v|.
Top block at offset m with k legs: labels {u, v} = numbers {u, x} = [m+1, m+2k] and 0 < x < u.
Split T: every equation a + b = c (sum leg v + x = u, difference leg u + x = v) has [a>T]+[b>T] = [c>T].
Excess of a split T: e = top - 2T.  Class E_e(m): blocks at offset m with a split of excess e.

Families (blocks at offset T with 2T+c legs and split 2T+c-1), written out from the texts:
  H_2  ladder (topblock2 B2)
  H_5  cap_5 made contiguous (explicit form of referee_topblock4_AA)
  H_8  topblock4 REPORT L3
Merge (L2): B in E_e at split T + H_c(T)  ->  E_{2-e} at split T' = 3T + (c-1) + e.
"""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
BASEFILE = os.path.join(HERE, 'bases5.json')

def check(m, legs):
    k = len(legs); tgt = list(range(m + 1, m + 2 * k + 1))
    if sorted([u for u, v in legs] + [v for u, v in legs]) != tgt: return False
    if sorted([u for u, v in legs] + [abs(u - v) for u, v in legs]) != tgt: return False
    return all(0 < abs(u - v) < u for u, v in legs)

def replay(m, legs):
    """second checker: deal the numbers from the largest down, one at a time.  Each number z must be
    taken by exactly one leg, either as its first number (z = u, needs the label u unused as an inner so far)
    or as its second (z = |u - v|); every label is used exactly once."""
    k = len(legs); top = m + 2 * k
    first = {}; second = {}
    for i, (u, v) in enumerate(legs):
        first.setdefault(u, []).append(i); second.setdefault(abs(u - v), []).append(i)
    lab = {}
    for i, (u, v) in enumerate(legs):
        for z in (u, v):
            if z in lab or not (m < z <= top): return False
            lab[z] = i
    got = [0] * k
    for z in range(top, m, -1):
        a = len(first.get(z, [])); b = len(second.get(z, []))
        if a + b != 1: return False
        for i in first.get(z, []) + second.get(z, []): got[i] += 1
    return all(g == 2 for g in got) and all(0 < abs(u - v) < u for u, v in legs)

def eqs(legs):
    out = []
    for u, v in legs:
        x = abs(u - v)
        out.append((v, x, u) if v < u else (u, x, v))
    return out

def is_split(legs, T):
    return all((a > T) + (b > T) == (c > T) for a, b, c in eqs(legs))

def splits(m, legs):
    return [T for T in range(m, m + 2 * len(legs) + 1) if is_split(legs, T)]

def shift(legs, T, d):
    s = lambda z: z + d if z > T else z
    return [(s(u), s(v)) for u, v in legs]

def graph_to_legs(E):
    """E: edges (a, b, kind); '+' = sum edge (label a+b), '-' = difference edge from o*=a to x*=b (label a-b).
    Every vertex has degree 2; orient every cycle (difference edge forwards); leg (cur+nxt, cur) or (cur-nxt, cur)."""
    adj = {}
    for i, (a, b, kd) in enumerate(E):
        adj.setdefault(a, []).append(i); adj.setdefault(b, []).append(i)
    if any(len(x) != 2 for x in adj.values()): return None
    used = [False] * len(E); legs = []
    def walk(start, e0):
        cur, e = start, e0
        while True:
            used[e] = True; a, b, kd = E[e]
            nxt = b if a == cur else a
            if kd == '+': legs.append((cur + nxt, cur))
            else:
                if (cur, nxt) != (a, b): return False
                legs.append((cur - nxt, cur))
            cur = nxt
            if cur == start: return True
            nx = [i for i in adj[cur] if not used[i]]
            if not nx: return False
            e = nx[0]
    for i, (a, b, kd) in enumerate(E):
        if kd == '-' and not used[i]:
            if not walk(a, i): return None
    for v in sorted(adj):
        for i in adj[v]:
            if not used[i]:
                if not walk(v, i): return None
    return legs

def H(c, T):
    """block at offset T with 2T+c legs and split 2T+c-1"""
    if c == 2:   # ladder: X_j = T+j, Y_j = 2T+2+j (j = 1..T+1), i* = 2T+2
        X = lambda j: T + j; Y = lambda j: 2*T + 2 + j
        L = [(X(j) + Y(j), X(j)) for j in range(1, T+2)]
        L += [(Y(j) + X(j+1), Y(j)) for j in range(1, T+1)]
        return L + [(2*T + 2, Y(T+1))]
    if c == 5:   # referee AA: low n+v (v=1..n+3), high 3n+5+j (j=1..n+2), then labels > 2n+4 move down by n
        n = T; lo = lambda v: n + v; hi = lambda j: 3*n + 5 + j
        E = []
        for j in range(2, n + 1): E += [(lo(j), hi(j), '+'), (lo(j + 3), hi(j), '+')]
        E += [(lo(2), hi(1), '+'), (lo(4), hi(1), '+')]
        E += [(lo(n + 1), hi(n + 1), '+'), (lo(n + 2), hi(n + 2), '+'), (lo(n + 3), hi(n + 2), '+')]
        E += [(lo(1), lo(3), '+'), (hi(n + 1), lo(1), '-')]
        L = graph_to_legs(E)
        return shift(L, 2*n + 4, -n) if L is not None else None
    if c == 8:   # topblock4 L3: X_v = T+v, Y_i = 2T+9+i
        X = lambda v: T + v; Y = lambda i: 2*T + 9 + i
        E = []
        for i in range(1, T): E += [(Y(i), X(i + 2), '+'), (Y(i), X(i + 7), '+')]
        E += [(2*T + 3, T + 1, '-'), (T + 1, T + 6, '+')]
        E += [(T+3, 2*T+8, '+'), (2*T+8, T+4, '+'), (T+5, 2*T+9, '+'), (2*T+9, T+7, '+'),
              (2*T+2, 3*T+9, '+'), (3*T+9, 2*T+4, '+'), (2*T+5, 3*T+10, '+'), (3*T+10, 2*T+6, '+')]
        return graph_to_legs(E)

def merge(B, T, top_B, Hl, S):
    """B: block with split T and top label top_B; Hl: block at offset T with split S."""
    return shift(B, T, S - T) + shift(Hl, S, top_B - T)

def partner(e): return 2 - e
def classes(m): return (1, -1, 3) if m % 2 else (0, 2, -2)
def kof(m, e, T): return T + (e - m) // 2          # top m + 2k = 2T + e
def Tof(m, e, k): return k + (m - e) // 2

def load():
    try: return json.load(open(BASEFILE))
    except Exception: return {}

BASES = load()

def source(m, e, T):
    """for a class-e target T, the (source class, source T, s) used by the recursion"""
    ep = partner(e)
    for s in (1, 4, 7):
        if (T - s - ep) % 3 == 0:
            Tp = (T - s - ep) // 3
            if Tp % 3 == (-ep) % 3: return ep, Tp, s

def cls(m, e, T, bases=None):
    """block in E_e(m) with split T: stored if present, else by the recursion"""
    bases = BASES if bases is None else bases
    st = bases.get(f"{m}:{e}", {})
    if str(T) in st: return [tuple(x) for x in st[str(T)]]
    ep, Tp, s = source(m, e, T)
    if Tp < 1: raise ValueError((m, e, T))
    Bp = cls(m, ep, Tp, bases)
    return merge(Bp, Tp, 2*Tp + ep, H(s + 1, Tp), 2*Tp + s)

def build(m, k, bases=None):
    bases = BASES if bases is None else bases
    st = bases.get(f"{m}:direct", {})
    if str(k) in st: return [tuple(x) for x in st[str(k)]], None
    for e in classes(m):
        T = Tof(m, e, k)
        if T % 3 == (-e) % 3: return cls(m, e, T, bases), (e, T)
