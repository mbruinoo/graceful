"""Second program for the samples of tri.cpp. It shares no code with the first: it reads the certificates of emit.cpp and tests them from the definitions.
  python3 check_tri.py need  CERT... > ask.txt          the small pieces that need an explicit labelling
  ./pieces TABDIR < ask.txt > got.txt
  python3 check_tri.py check got.txt CERT...            tests everything
Every pair (p,q) that is no corner must be a pair of Statement T, or have a certificate, or be excluded by the count mod 2 (derived again here).
Pieces: a pair of T with at least 26 nodes that the count mod 2 does not exclude, or an explicit labelling, tested here."""
import sys
from collections import Counter
def nodes(w):  # side, edges, spine nodes in reading order
    side, E, sp = [], [], []
    for i, c in enumerate(w):
        v = len(side); side.append(i % 2)
        if sp: E.append((sp[-1], v))
        sp.append(v)
        for k in range(int(c)): side.append((i + 1 + k) % 2); E.append((v + k, v + k + 1))
    return side, E, sp
def cnt(w, s=0):  # nodes on side 0 / 1 when the first spine node is on side s
    a = [0, 0]
    for i, c in enumerate(w):
        for k in range(int(c) + 1): a[(i + k + s) % 2] += 1
    return a
def low(p, q): return min(p, q) <= 4 and not (min(p, q) == 0 and max(p, q) <= 4)
def corner(p, q): return min(p, q) == 0 and max(p, q) <= 4
def ptype(w): m = w[3:-3]; return set(m) <= {"1"} or all(m[i] + m[i + 1] in ("20", "02") for i in range(len(m) - 1)) and "1" not in m
def excluded(w, p, q):  # the count mod 2 with forcing, notes/proofs/lobster_anyletters_26dec.md section 2
    side, E, sp = nodes(w); n = len(side); nb = [[] for _ in side]
    for u, v in E: nb[u].append(v); nb[v].append(u)
    c = [side.count(0), side.count(1)]; at = {sp[0]: p, sp[-1]: q}
    for v, x in ((sp[0], p), (sp[-1], q)):
        for top in (False, True):
            pl = lambda u, y: c[side[u]] - 1 - y if top else y
            if len(nb[v]) == 1 and x == pl(v, 0):
                u = nb[v][0]; at[u] = pl(u, 0)
                if len(nb[u]) == 2: z = sum(nb[u]) - v; at[z] = pl(z, 1)
    tot = 0
    for s in (0, 1):
        two = [v for v in range(n) if side[v] == s and len(nb[v]) == 2]; odd = [v for v in range(n) if side[v] == s and len(nb[v]) != 2]
        if all(v in at for v in two): tot += sum(at[v] for v in two)
        elif all(v in at for v in odd): tot += c[s] * (c[s] - 1) // 2 - sum(at[v] for v in odd)
        else: return False
    return (tot - (c[0] - 1) * (c[1] - 1)) % 2 == 1
C = {}
def info(w):
    if w not in C: a = cnt(w); t = (len(w) - 1) % 2; C[w] = (sum(a), a[0], a[t], t, ptype(w))
    return C[w]
def by_T(w, e, f):
    n, A, B, t, pt = info(w); return n >= 26 and (t or e != f) and (low(e, f) or low(A - 1 - e, B - 1 - f)) and not (pt and excluded(w, e, f))
def good(w, at, e, f):  # an explicit alpha-labelling with its ends on e, f
    side, E, sp = nodes(w)
    if len(at) != len(side) or at[sp[0]] != e or at[sp[-1]] != f: return False
    return all(sorted(p for p, s in zip(at, side) if s == x) == list(range(side.count(x))) for x in (0, 1)) and sorted(at[u] + at[v] for u, v in E) == list(range(len(E)))
def core(F, E, es, p, q, U, V, h):  # own search: F and E mixed on the lowest places, sums 0..k-2 without h; first node of F on p, last of E on q, last spine node of F on U, first of E on V
    side, ed, fix = [], [], {}
    for w, s, first in ((F, 0, True), (E, es, False)):
        sd, e2, sp = nodes(w); o = len(side); side += [x ^ s for x in sd]; ed += [(a + o, b + o) for a, b in e2]
        if w:
            for v, x in ((sp[0], p if first else V), (sp[-1], U if first else q)):
                if fix.setdefault(v + o, x) != x: return False
    k = len(side); par = {b: a for a, b in ed}; c = [side.count(0), side.count(1)]; at = [-1] * k; want = set(range(k - 1)) - ({h} if h is not None else set())
    if len(want) != len(ed): return False
    def rec(i, used, sums):
        if i == k: return sums == want
        for x in ([fix[i]] if i in fix else range(c[side[i]])):
            if not 0 <= x < c[side[i]] or (side[i], x) in used: continue
            if i in par:
                t = x + at[par[i]]
                if t in sums or t not in want: continue
                n2 = sums | {t}
            else: n2 = sums
            at[i] = x
            if rec(i + 1, used | {(side[i], x)}, n2): return True
        return False
    return rec(0, frozenset(), frozenset())
CM = {}
def cert(w, z):  # -> list of (piece, e, f) that must be labelled, or None if the certificate is wrong
    k, p, q, fo = z[0], *map(int, z[1:4]); a = cnt(w); t = (len(w) - 1) % 2; A, B = a[0], a[t]
    if fo & 2: p, q = A - 1 - p, B - 1 - q
    if fo & 1:
        p, q = q, p; w = w[::-1]; a = cnt(w)
    r = list(map(int, z[4:])); last = (len(w) - 1) % 2
    if k == "L":
        m = r[0]; cut = [0] + r[1:m] + [len(w)]; X = [r[m + 3 * i:m + 3 * i + 3] for i in range(m)]
        if sorted(x[0] for x in X) != list(range(m)) or cut != sorted(set(cut)): return None
        P = [w[cut[i]:cut[i + 1]] for i in range(m)]; c = [cnt(P[i], cut[i] % 2) for i in range(m)]
        lo = [[sum(c[j][s] for j in range(m) if X[j][0] < X[i][0]) for s in (0, 1)] for i in range(m)]
        first = [X[i][1] + lo[i][cut[i] % 2] for i in range(m)]; end = [X[i][2] + lo[i][(cut[i + 1] - 1) % 2] for i in range(m)]
        border = sorted(sum(sum(c[j]) for j in range(m) if X[j][0] <= l) - 1 for l in range(m - 1))
        if first[0] != p or end[-1] != q or sorted(end[i] + first[i + 1] for i in range(m - 1)) != border: return None
        return [(P[i], X[i][1], X[i][2]) for i in range(m)]
    fa, cc, eb, e1, e2, f1, f2 = r; L = len(w); F, M1, M2, E = w[:fa], w[fa:cc], w[cc:L - eb], w[L - eb:]
    m1, m2 = cnt(M1, fa % 2), cnt(M2, cc % 2); fc, ec = cnt(F), cnt(E, (L - eb) % 2); co = [fc[0] + ec[0], fc[1] + ec[1]]; K = sum(co); n1 = sum(m1)
    sa, sl, sr, se = fa % 2, (cc - 1) % 2, cc % 2, (L - eb - 1) % 2
    s1, e_1, s2, e_2 = m1[sa] - 1 - e1, m1[sl] - 1 - e2, f1 + m1[sr] + co[sr], f2 + m1[se] + co[se]  # true places of the ends of M1 and M2
    mid = e_1 + s2; base = n1  # core sums start at n1, so the sums n1-1, n1+h, n1+K-1 are free
    free = {n1 - 1, n1 + K - 1}
    if (not F and s1 != p) or (not E and e_2 != q): return None
    for h in (range(K - 1) if F and E else [None]):
        fr = free | ({n1 + h} if h is not None else set()); rest = fr - {mid}
        if mid not in fr: continue
        for x in ([y for y in rest] if F else [None]):
            y = next(iter(rest - {x})) if E else None
            U = x - s1 - m1[1 - sa] if F else None; V = y - e_2 - m1[1 - se] if E else None
            key = (F, E, (L - eb) % 2, p - m1[0] if F else None, q - m1[last] if E else None, U, V, h)
            if key not in CM: CM[key] = core(*key)
            if CM[key]: return [(M1, s1, e_1), (M2, f1, f2)]
    return None
def main():
    mode = sys.argv[1]; files = sys.argv[2:]; got = {}
    if mode == "check":
        for l in open(files.pop(0)):
            z = l.split()
            if z[3] != "NONE":
                key = (z[0], int(z[1]), int(z[2])); assert good(z[0], list(map(int, z[3:])), key[1], key[2]), l; got[key] = 1
    ask = set(); H = Counter(); bad = 0
    for fn in files:
        w = None; todo = set()
        for l in open(fn):
            z = l.split()
            if z[0] == "W":
                bad += len(todo); w = z[1]; n, A, B, t, _ = info(w); H["words"] += 1; todo = set()
                for p in range(A):
                    for q in range(B):
                        if not t and p == q: continue
                        if corner(p, q) or corner(A - 1 - p, B - 1 - q): H["corner"] += 1
                        elif low(p, q) or low(A - 1 - p, B - 1 - q): H["pair of T"] += 1
                        else: todo.add((p, q))
                continue
            pq = (int(z[1]), int(z[2])); assert pq in todo; todo.discard(pq)
            if z[0] == "X":
                if excluded(w, *pq): H["excluded, derived again"] += 1
                else: bad += 1
                continue
            c = cert(w, z) if z[0] != "M" else None
            if c is None: bad += 1; print("BAD", w, l.strip(), file=sys.stderr) if bad < 6 else None; continue
            H["layout " + ("core" if z[0] == "C" else z[4] + " pieces")] += 1
            for x in c:
                if not by_T(*x):
                    ask.add(x)
                    if mode == "check" and x not in got: H["piece without labelling"] += 1
        bad += len(todo)
    if mode == "need":
        for x in sorted(ask): print(*x)
    print(dict(H), "explicit pieces", len(ask), "of them longer than 25 nodes", sum(info(x[0])[0] > 25 for x in ask), "BAD", bad, file=sys.stderr if mode == "need" else sys.stdout)
if __name__ == "__main__": main()
