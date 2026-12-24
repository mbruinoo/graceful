"""Follows section 8 of aprime_24dec.md literally (first step free, last step on any place q >= h), n >= 95."""
import random, sys, re
A = sys.argv; sys.argv = ["", "0", "66", "67", "1"]; from recipe import *; sys.argv = A
def ends(w, q):
    L = len(w); S = sides(w); g = (L - 1) % 2; G = S[g]; h = G - 1 - q; a = [0, 0]; k = 0; cnt = lambda c: sides(w[:c])
    for i, l in enumerate(w):
        a[i % 2] += 1; a[1 - i % 2] += l == "1"
        if i % 2 == g and a[g] <= q: k = i + 1
    if nodes(w[k:]) >= 26:
        if re.fullmatch("01*00", w) and q == cnt(k)[g]: k -= 1; tag = "1 T3"
        else: tag = "1"
        x, y = w[:k], w[k:]; a = cnt(k); P = a[(k - 1) % 2]; c = q - a[g]; d0 = mu(nodes(y)); assert c in (0, 1) and d0 + 1 <= S[k % 2] - a[k % 2] - 2 and d0 + 1 <= P - 1, (w, q, tag)
        ds = [d for d in (d0, d0 + 1) if not (zed(x) and (P - 1 - d) % 2) and not excluded(y[::-1], c, d)]
    else:
        k = max(c for c in range(k + 1) if nodes(w[c:]) >= 25)
        if 2 * cnt(k)[(k - 1) % 2] < nodes(w[:k]): k -= 1
        t = lambda: sides(w[k:])[(g - k) % 2] - 1 - h; tag = "2"
        if (zed(w[k:]) and t() % 2) or (re.fullmatch("1*00", w[k:]) and t() == 0 and zed(w[:k])): k -= 2; tag = "2 T"
        x, y = w[:k], w[k:]; P = cnt(k)[(k - 1) % 2]; assert P >= 7 and (nodes(y) <= 29 or nodes(y) <= 32 and "0" not in y[4:-2])
        ds = [d for d in range(1, 7) if not (zed(x) and (P - 1 - d) % 2) and not excluded(y, d, t())]
    assert nodes(x) >= 18 and ds, (w, q, tag); stat[tag] = stat.get(tag, 0) + 1
stat.clear(); random.seed(3); N = 0
def low(n, side):                    # words in which the side of the last step is as small as possible, slightly disturbed
    w = "".join("1" if (i % 2 == side) else "0" for i in range(n)); w = list(w[: 2 * n // 3]); [w.__setitem__(random.randrange(len(w)), "1") for _ in range(random.randrange(4))]; w = "".join(w)
    return w if len(w) % 2 == 1 - side or side == 0 else w[1:]
ws = [rnd(random.randint(95, 300)) for _ in range(int(sys.argv[1]))] + [low(random.randint(95, 200), random.randrange(2)) for _ in range(int(sys.argv[1]))]
ws += [u + "1" * j + v for j in range(46, 80) for u in ("", "0", "00") for v in ("", "0", "00")]
for w in ws:
    if nodes(w) < 95: continue
    G = sides(w)[(len(w) - 1) % 2]
    for q in range((G) // 2, G):
        if q >= G - 1 - q and not (zed(w) and q % 2): ends(w, q); N += 1
print("demands", N, "no failure;", stat)
