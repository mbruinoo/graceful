"""Follows the hand part of SLOPE.md (= sections 4 and 5 of aprime_24dec.md with new sizes) literally: which cut, which d, and tests every inequality and both parities.
python3 recipe.py N LO HI SEED [list]   random words; python3 recipe.py few LO HI   all words with at most 2 bare steps, extreme and random q
From reader B's recipe.py. python3 recipe.py ends N LO HI SEED   words with long leafed ends, every q. Slope: CA/CB (default 26/100), shortest piece M0 (27)."""
import random, sys, re, os
CA, CB, M0 = (int(os.environ.get(k, d)) for k, d in (('CA', 26), ('CB', 100), ('M0', 27)))
mu = lambda n: CA * n // CB - 3
def sides(w): s = [0, 0]; [(s.__setitem__(i & 1, s[i & 1] + 1), s.__setitem__(1 - (i & 1), s[1 - (i & 1)] + int(a))) for i, a in enumerate(w)]; return s
nodes = lambda w: len(w) + w.count("1")
def excluded(w, p, q):
    S = sides(w); L = len(w); F, G = S[0], S[(L - 1) % 2]; D = (S[0] - 1) * (S[1] - 1) + (p if w[0] == "1" else 0) + (q if w[-1] == "1" else 0)
    for i in range(1, L - 1):
        if w[i] == "1": continue
        if i == 1 and w[0] == "0" and p in (0, F - 1): D += 0 if p == 0 else S[1] - 1
        elif i == L - 2 and w[-1] == "0" and q in (0, G - 1): D += 0 if q == 0 else S[i % 2] - 1
        else: return False
    return D % 2 == 1
comb = lambda w: "0" not in w
zed = lambda w: w[0] == "0" and "0" not in w[1:]
def theta(w): return mu(nodes(w)) - (comb(w) or zed(w))             # w read from the end that has the small place
def legal(w, p): return p in (0, 1) or (p == 2 and (comb(w) or re.fullmatch("1+01", w)))
def is_known_leafed(x, p): return x[-1] == "1" and ("0" not in x or zed(x) or (x[:2] == "00" and "0" not in x[2:] and p == 0))
stat = {}
def recipe(w, p, q):
    L = len(w); S = sides(w); g = (L - 1) % 2; G = S[g]; h = G - 1 - q; A = [0, 0]; k = 0
    for i, a in enumerate(w):
        A[i % 2] += 1; A[1 - i % 2] += a == "1"
        if i % 2 == g and A[g] <= q: k = i + 1
    cnt = lambda c: sides(w[:c]); x, y = w[:k], w[k:]
    if nodes(y) >= M0 + 2:                                                  # Case 1
        c = q - cnt(k)[g]; assert c in (0, 1); tag = "1"
        if re.fullmatch("1+0", x) and p == 1:
            if c == 1: k += 1; tag = "1 T1 later"
            else:
                k -= 1; tag = "1 T1 earlier"
                if zed(w[k:]): k -= 1; tag = "1 F"
        elif c == 0 and re.fullmatch("1*00", y) and is_known_leafed(x, p): k -= 1; tag = "1 T3"
        x, y = w[:k], w[k:]; A = cnt(k); P = A[(k - 1) % 2]; Q = S[k % 2] - A[k % 2]; c = q - A[g]; yr = y[::-1]
        assert nodes(x) >= M0 and nodes(y) >= M0 and mu(M0) >= 4 and legal(x, p) and legal(yr, c), (w, p, q, tag)
        d0 = theta(yr); ds = []
        for d in (d0, d0 + 1):
            e = P - 1 - d; assert 1 <= d <= Q - 2 and theta(x) <= e, (w, p, q, tag, d, e)
            if not excluded(x, p, e) and not excluded(yr, c, d): ds.append(d)
    else:                                                               # Case 2
        k = max(c for c in range(k + 1) if nodes(w[c:]) >= M0 + 1)
        A = cnt(k)
        if 2 * A[(k - 1) % 2] < A[0] + A[1]: k -= 1
        A = cnt(k); assert 2 * A[(k - 1) % 2] >= A[0] + A[1] and M0 + 1 <= nodes(w[k:]) <= M0 + 4; tag = "2"
        t = lambda: sides(w[k:])[(g - k) % 2] - 1 - h
        x, y = w[:k], w[k:]
        if re.fullmatch("1+0", x) and p == 1:
            k -= 1; tag = "2 T1"
            if zed(w[k:]) and t() % 2: k -= 1; tag = "2 T1 twice"
        elif zed(y) and t() % 2:
            k -= 2; tag = "2 T2"
            if re.fullmatch("1+0", w[:k]) and p == 1: k += 1; tag = "2 T2 back"
        elif re.fullmatch("1*00", y) and t() == 0 and is_known_leafed(x, p): k -= 2; tag = "2 T3"
        x, y = w[:k], w[k:]; A = cnt(k); P = A[(k - 1) % 2]; m = nodes(y); T = t()
        assert M0 + 1 <= m <= M0 + 5 or (m <= M0 + 8 and "0" not in y[4:-2]), (w, p, q, tag); assert nodes(x) >= M0 and legal(x, p) and 0 <= T < sides(y)[(g - k) % 2]
        assert P - 7 >= theta(x) and 2 * P >= nodes(x) - 1, (w, p, q, tag)
        ds = [d for d in range(1, 7) if not excluded(x, p, P - 1 - d) and not excluded(y, d, T)]
    assert ds, ("parity", w, p, q, tag); stat[tag] = stat.get(tag, 0) + 1; return k, ds
def rnd(n):
    a, b = random.random(), random.random(); b = a if random.random() < .5 else b
    if random.random() < .4: a, b = a * .1, b * .1
    while True:
        w = ""; m = 0
        while m < n:
            bare = random.random() < (a if len(w) % 2 else b)
            if n - m == 1: bare = True
            if bare and w.endswith("00"):
                if n - m == 1: break
                bare = False
            w += "0" if bare else "1"; m += 1 if bare else 2
        if m == n: return w
def test(w, qs, ps=(0, 1), low=0, out=False):
    global dem; n = nodes(w); G = sides(w)[(len(w) - 1) % 2]
    for p in ps:
        for q in qs(mu(n) - low, G):
            if mu(n) - low <= q < G and not excluded(w, p, q):
                k, ds = recipe(w, p, q); dem += 1
                if out: print("CUT", w, p, q, k, *ds)
dem = 0
some = lambda lo, G: {lo, lo + 1, lo + 2, G - 1, G - 2, G - 3, *(random.randrange(lo, max(lo + 1, G)) for _ in range(4))}
if sys.argv[1] == "few":
    for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        L2 = [(n + b) // 2 for b in range(3)]
        if n % 2 == 0: ws = ["1" * (n // 2)] + ["1" * i + "0" + "1" * (j - i - 1) + "0" + "1" * (n // 2 + 1 - j - 1) for i in range(n // 2 + 1) for j in range(i + 1, n // 2 + 1)]
        else: ws = ["1" * i + "0" + "1" * ((n + 1) // 2 - 1 - i) for i in range((n + 1) // 2)]
        for w in ws:
            assert nodes(w) == n; test(w, lambda lo, G: range(lo, G))
            if comb(w): test(w, lambda lo, G: range(lo, G), (0, 1, 2), 1)
            if zed(w): test(w, lambda lo, G: range(lo, G), (0, 1), 1)
            if re.fullmatch("1+01", w): test(w, lambda lo, G: range(lo, G), (2,))
elif sys.argv[1] == "ends":                                             # words made to meet the branches T1, T2, T3, F: leafed ends, few bare steps in front
    random.seed(int(sys.argv[5]))
    for j in range(12, 18):                                              # for the branch 'T2 back'
        for k in range(20, 60):
            w = '1' * k + '0100' + '1' * j
            if int(sys.argv[3]) <= nodes(w) <= int(sys.argv[4]): test(w, lambda lo, G: range(lo, G))
    for _ in range(int(sys.argv[2])):
        n = random.randint(int(sys.argv[3]), int(sys.argv[4])); j = random.randint(8, 20); y = random.choice(["0" + "1" * j, "1" * j + "00", "10" + "1" * j, "000"[:random.randint(1, 2)] + "1" * j, "1" * j + "0"])
        m = n - nodes(y); a = random.randint(0, m // 2 - 6); f = random.choice(["", "0", "00"]); r = random.choice([rnd(max(2, m - 2 * a - len(f))), "0" + "1" * ((m - 2 * a - len(f)) // 2 - 1), "010" + "1" * 9, "01010" + "1" * 5, "10101010"]); w = f + "1" * a + r + y
        if "000" in w or not int(sys.argv[3]) <= nodes(w): continue
        test(w, lambda lo, G: range(lo, G))
else:
    random.seed(int(sys.argv[4]))
    for _ in range(int(sys.argv[1])): test(rnd(random.randint(int(sys.argv[2]), int(sys.argv[3]))), some, out=len(sys.argv) > 5)
print(sys.argv[1:], "demands", dem, "no failure;", dict(sorted(stat.items())))
