"""All eight layouts of INNER3.md, built from listed labellings of small pieces and tested from the definition.
For every success: the labelling is graceful with a split value, v is on (nodes of the lower pieces on v's side) + (place of v in B). Args: seconds. No table, no A'."""
import random, sys, time
LAY = {"U": ("XBY", "BXY"), "I": ("XMBY", "MBXY"), "S": ("XBMY", "XMBY"), "L0": ("XBMY", "MBXY"), "L1": ("XBMY", "MXBY"),
       "L2": ("XBMNY", "NXBMY"), "L4": ("XBMNY", "NMXBY"), "R2": ("XMBNY", "XNBMY")}       # word order, heights low to high
def sides(w):
    s = [0, 0]
    for i, a in enumerate(w): s[i % 2] += 1; s[1 - i % 2] += a == "1"
    return s
def labs(w):                                                            # (places of spine nodes, places of leaves), side = parity of step
    S, L, out = sides(w), len(w), []
    def go(i, st, lf, use, sums):
        if i == L: out.append((st, lf)); return
        d = i % 2
        for p in range(S[d]):
            if (d, p) in use or (i and p + st[-1] in sums): continue
            s2 = sums | ({p + st[-1]} if i else set()); u2 = use | {(d, p)}
            if w[i] == "0": go(i + 1, st + [p], lf + [None], u2, s2); continue
            for q in range(S[1 - d]):
                if (1 - d, q) not in u2 and p + q not in s2: go(i + 1, st + [p], lf + [q], u2 | {(1 - d, q)}, s2 | {p + q})
    go(0, [], [], frozenset(), frozenset()); return out
def test(W, H, P, iv):                                                  # put pieces at their heights, no joining rule used; test the definition
    w = "".join(W[c] for c in W); st = []; lf = []; o = 0; sz = {}
    for c in W: a = sides(W[c]); sz[c] = a if o % 2 == 0 else a[::-1]; o += len(W[c])
    o = 0
    for c in W:
        lo = [sum(sz[e][s] for e in H[:H.index(c)]) for s in (0, 1)]
        for i in range(len(W[c])):
            s = (o + i) % 2; st.append(P[c][0][i] + lo[s]); q = P[c][1][i]; lf.append(None if q is None else q + lo[1 - s])
        o += len(W[c])
    n = len(w) + w.count("1"); N = [p if i % 2 == 0 else n - 1 - p for i, p in enumerate(st)]
    F = [None if q is None else (q if i % 2 else n - 1 - q) for i, q in enumerate(lf)]
    E = [abs(a - b) for a, b in zip(N, N[1:])] + [abs(N[i] - F[i]) for i in range(len(w)) if F[i] is not None]
    return sorted(N + [q for q in F if q is not None]) == list(range(n)) and sorted(E) == list(range(1, n)), st[iv], sz
def run(name, lim):
    order, H = LAY[name]; bank = {}; ok = wrong = 0; ex = None; t0 = time.time(); trees = set()
    ST = {"L2": dict(X=(1, 2), B=(1, 2), M=(2, 3), N=(3, 5), Y=(5, 6)), "L4": dict(X=(1, 2), B=(1, 2), M=(2, 4), N=(3, 5), Y=(5, 6)), "R2": dict(X=(4, 5), M=(2, 3), B=(1, 2), N=(2, 3), Y=(4, 6))}.get(name, dict.fromkeys(order, (3, 5)))    # steps per piece
    if name in ("L0", "L1"): ST = dict(X=(1, 3), B=(2, 3), M=(3, 5), Y=(4, 6))
    pick = lambda c: random.choice([q for q in ("".join(random.choice("0111") for _ in range(random.randint(*ST[c]))) for _ in range(20)) if "000" not in q])
    while time.time() - t0 < lim:
        W = {c: pick(c) for c in order}
        if any(W[c] not in bank and bank.setdefault(W[c], labs(W[c])) is None for c in order) or not all(bank[W[c]] for c in order): continue
        P = {}; off = {}; o = 0; sz = {}
        for c in order: off[c] = o; a = sides(W[c]); sz[c] = a if o % 2 == 0 else a[::-1]; o += len(W[c])
        # joins in the order that keeps heights consecutive: the sum on each joining edge must be the one number left free between the two blocks
        good = True
        def edges():
            for a, b in zip(order, order[1:]): yield a, b
        lowc = lambda c, s: sum(sz[e][s] for e in H[:H.index(c)])
        free = set(range(sum(sum(sz[c]) for c in order) - 1))
        for c in order: k = lowc(c, 0) + lowc(c, 1); free -= set(range(k, k + sum(sz[c]) - 1))
        for _ in range(300):
            P = {order[0]: random.choice(bank[W[order[0]]])}; left = set(free); good = True
            for a, b in edges():
                za = (off[a] + len(W[a]) - 1) % 2; p = P[a][0][-1] + lowc(a, za); add = lowc(b, 1 - za)
                c = [q for q in bank[W[b]] if p + q[0][0] + add in left]
                if not c: good = False; break
                P[b] = random.choice(c); left.discard(p + P[b][0][0] + add)
            if good: break
        if not good: continue
        j = random.randrange(len(W["B"])); iv = off["B"] + j; g, pl, z = test(W, H, P, iv)
        if g and pl == P["B"][0][j] + sum(z[e][iv % 2] for e in H[:H.index("B")]): ok += 1; trees.add("".join(W[c] for c in order))
        else: wrong += 1; ex = W
    return f"{name}: built and right {ok} ({len(trees)} different trees), wrong {wrong} {ex or ''}"
if __name__ == "__main__":
    from multiprocessing import Pool
    random.seed(3); lim = float(sys.argv[1]) if len(sys.argv) > 1 else 20
    with Pool(4) as p: print("\n".join(p.starmap(run, [(k, lim) for k in LAY])))
