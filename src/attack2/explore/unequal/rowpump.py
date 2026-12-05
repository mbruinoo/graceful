"""Lemma U1 in action for (J,B,M): find a seam of offset K=JB with all hubs <= p < all mids,
realise H-K as a row (sigma, pi), insert q rows at the seam, and check every result against
the definition (independent checker check.py)."""
from ublocks import realize
from check import check_banana_BM
def seam_rows(st, K):
    hubs = [h for x, hs in st for h, L in hs]; mids = [x for x, hs in st]
    E = []
    for x, hs in st:
        E.append((x, x))
        for h, L in hs:
            E.append((max(x, h), abs(x - h))); E += [(max(h, l), abs(h - l)) for l in L]
    out = []
    for p in range(max(hubs), min(mids)):
        non = [L for u, L in E if u <= p]
        if sorted(non) == list(range(1, len(non) + 1)) and p - len(non) == K: out.append(p)
    return out
def insert_rows(st, K, p, q):
    hubs = [h for x, hs in st for h, L in hs]
    blk = realize([h - K for h in hubs])
    if blk is None: return None
    # assign each hub its (sigma, pi) by shift value (shifts are distinct)
    by = {t: (s, pp) for t, s, pp in blk}
    sh = lambda v: v + q * K if v > p else v
    new = []
    for x, hs in st:
        nh = []
        for h, L in hs:
            s, pp = by[h - K]
            extra = [p + r * K + pp for r in range(q)]
            nh.append((h, [sh(l) for l in L] + extra))
        new.append((sh(x), nh))
    return new
if __name__ == "__main__":
    import sys, json
    for line in open(sys.argv[1]):
        J, B, M, st = json.loads(line)
        K = J * B; ps = seam_rows(st, K)
        assert ps, (J, B, M)
        for q in range(0, 61):
            new = insert_rows(st, K, ps[0], q)
            assert new is not None and check_banana_BM(J, B, M + q, new) is None, (J, B, M, q)
        print("(J,B)=(%d,%d): base M0=%d, seam p=%d, rows inserted q=0..60: all pass" % (J, B, M, ps[0]))
