"""Second program for nearend.cpp.  Reads its sampled closed branches (SAMPLE=k nearend ... ), fills every unread stretch with random real letters
(large ones: a few hundred letters, not the sizes nearend used), carries the layout over, and tests it with check_tri.py from the definitions.
  python3 check_near.py need FILE [seed] > ask.txt ; ./pieces TABDIR < ask.txt > got.txt ; python3 check_near.py check FILE got.txt [seed]
'X' lines (branches called impossible) are tested too: in the filled word W must not be the last heavy window, or an end of the word breaks C1."""
import sys, random, re
from collections import Counter
from check_tri import cnt, cert, by_T, good
S = 6
def bad(w): return "000" in w or any(x in w for x in ("1" * S, ("20" * S)[:S], ("02" * S)[:S]))
def fill(g, left, right, side, odd, want=None):  # letters between left and right, first on the given side; number of letters odd or even; exact counts if want
    ctx = left[-S:]
    if want is None:
        while True:
            x = ""; n = 2 * g.randrange(150, 400) + odd
            while len(x) < n:
                c = g.choice("012")
                if not bad((ctx + x)[-S:] + c): x += c
            if not bad(x[-S:] + right[:S]): return x
    seen = set()
    def rec(x, a, b, s):
        if a == b == 0: return x if len(x) % 2 == odd and not bad((ctx + x)[-S:] + right[:S]) else None
        k = (len(x) % 2, a, b, (ctx + x)[-S:])
        if a > 2 * b + 2 or b > 2 * a + 2 or k in seen: return None
        seen.add(k)
        for c in g.sample("012", 3):
            m = cnt(c, s)
            if m[0] <= a and m[1] <= b and not bad((ctx + x)[-S:] + c):
                y = rec(x + c, a - m[0], b - m[1], s ^ 1)
                if y is not None: return y
        return None
    return rec("", want[0], want[1], side)
def lines(path, seed):
    g = random.Random(seed)
    for l in open(path):
        if l[0] != "@": continue
        t = l.split(); w = t[1]; i0, j0, p, q, k = map(int, t[2:7]); G = [tuple(map(int, t[7 + 2 * i:9 + 2 * i])) for i in range(k)]; c = t[7 + 2 * k:]
        out, pos, old, m, gi, ok = "", {}, [0, 0], 0, 0, True; ct = [[0, 0]]
        toks = re.findall("GG?|[012]", w); idx = 0; po = {0: 0}
        for n, x in enumerate(toks):
            rest = "".join(toks[n + 1:]).split("G")[0]
            if x[0] == "G":
                big = max(G[gi]) > 1000; f = fill(g, out, rest, len(out) % 2, len(x) % 2, None if big else G[gi])
                if f is None: ok = False; break
                add = G[gi]; gi += 1
            else: f = x; add = cnt(x, len(out) % 2)
            out += f; idx += len(x); po[idx] = len(out); old = [old[0] + add[0], old[1] + add[1]]
            while len(ct) <= idx: ct.append(None)
            ct[idx] = old[:]
        yield (w, out, po, ct, i0, j0, p, q, c) if ok else None
def carry(w, out, po, ct, i0, j0, p, q, c):  # the certificate for the filled word
    L, N = len(w), len(out); T = (N - 1) % 2; new = cnt(out[po[i0]:po[j0]], po[i0] % 2)
    p2, q2 = new[0] - (ct[j0][0] - ct[i0][0] - p), new[T] - (ct[j0][T] - ct[i0][T] - q)
    if c[0] == "X": return p2, q2, None
    fo = int(c[3]); r = list(map(int, c[4:])); v = out[::-1] if fo & 1 else out
    ps = lambda i: N - po[L - i] if fo & 1 else po[i]
    def size(i, j, first):  # old and new number of places on the side of the first / last letter of piece i..j
        s = (ps(i) if first else ps(j) - 1) % 2; n = cnt(v[ps(i):ps(j)], ps(i) % 2)[s]
        if fo & 1: a, b = ct[L - j], ct[L - i]; z = s if T == 0 else 1 - s; return b[z] - a[z], n
        return ct[j][s] - ct[i][s], n
    mv = lambda x, z: x if x < z[0] / 2 and z[0] != z[1] else x + z[1] - z[0]
    if c[0] == "L":
        m = r[0]; cut = [0] + r[1:m] + [L]; X = r[m:]; o = [m] + [ps(x) for x in cut[1:-1]]
        for t in range(m): o += [X[3 * t], mv(X[3 * t + 1], size(cut[t], cut[t + 1], True)), mv(X[3 * t + 2], size(cut[t], cut[t + 1], False))]
    else:
        a, m, b, e1, e2, f1, f2 = r; o = [ps(a), ps(m), N - ps(L - b), mv(e1, size(a, m, True)), mv(e2, size(a, m, False)), mv(f1, size(m, L - b, True)), mv(f2, size(m, L - b, False))]
    return p2, q2, [c[0]] + [str(x) for x in [p2, q2, fo] + o]
def impossible(out, i0, p, q, al, be):
    N = len(out); j = 0; pa, pb = [0], [0]; T = 1
    for i, c in enumerate(out): m = cnt(c, i % 2); pa.append(pa[-1] + m[0]); pb.append(pb[-1] + m[1])
    for i in range(i0 + 1, N):
        if pa[N] - pa[i] <= p:
            if pb[N] - pb[i] > q: return True
            continue
        j = max(j, i)
        while pa[j] - pa[i] <= p: j += 1
        if pb[j] - pb[i] > q: return True
    return False
if __name__ == "__main__":
    mode, path = sys.argv[1:3]; got = {}; H = Counter()
    if mode == "check":
        for l in open(sys.argv[3]):
            t = l.split()
            if len(t) > 3: got[t[0], int(t[1]), int(t[2])] = list(map(int, t[3:]))
        seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    else: seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    need = set()
    for z in lines(path, seed):
        if z is None: H["no filling exists"] += 1; continue
        w, out, po, ct, i0, j0, p, q, c = z; p2, q2, ce = carry(*z)
        if ce is None: H["impossible: ok" if impossible(out, po[i0], p2, q2, 0, 0) else "impossible: NOT CONFIRMED"] += 1; continue
        r = cert(out, ce)
        if r is None: H["layout WRONG"] += 1; print("WRONG", w, c, file=sys.stderr); continue
        fine = True
        for y in r:
            if by_T(*y): H["pieces by T"] += 1
            elif mode == "need": need.add(y)
            elif y in got and good(y[0], got[y], y[1], y[2]): H["pieces explicit"] += 1
            else: fine = False; H["piece MISSING"] += 1; print("MISSING", y, w, c, file=sys.stderr)
        H[c[0] + (" ok" if fine else " BAD")] += 1
    if mode == "need":
        for y in sorted(need): print(*y)
        print(dict(H), file=sys.stderr)
    else: print(dict(H))
