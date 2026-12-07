"""Own exact-cover enumerator of blocks (offset m, k legs). Items: label-slot z and number-slot z, z in [m+1, m+2k].
A leg (u,v) covers label-slots u,v and number-slots u,|u-v|."""
import itertools, random
def blocks(m, k, limit=None, seed=0):
    lo, hi = m + 1, m + 2 * k
    cands = []
    for u in range(lo, hi + 1):
        for v in range(lo, hi + 1):
            x = abs(u - v)
            if u != v and lo <= x < u:
                cands.append((u, v, frozenset([('L', u), ('L', v), ('N', u), ('N', x)])))
    # note: x == u impossible (v=0 or 2u... v=2u gives x=u, excluded by x<u); if u==x? excluded
    items = [(t, z) for t in 'LN' for z in range(lo, hi + 1)]
    byitem = {it: [] for it in items}
    for c in cands:
        if len(c[2]) < 4: continue          # a loop-like overlap (x == v) is allowed? handled below
        for it in c[2]: byitem[it].append(c)
    # loops: v = x (u = 2v) covers L_u, L_v, N_u, N_v : 4 distinct items - fine, nothing special.
    out = []
    chosen = []
    covered = set()
    rnd = random.Random(seed)
    def rec():
        if limit and len(out) >= limit: return
        best = None; bo = None
        for it in items:
            if it in covered: continue
            opts = [c for c in byitem[it] if not (c[2] & covered)]
            if best is None or len(opts) < len(bo):
                best, bo = it, opts
                if len(opts) == 0: return
        if best is None:
            out.append([(u, v) for u, v, _ in chosen]); return
        bo = list(bo); rnd.shuffle(bo)
        for c in bo:
            chosen.append(c); covered.update(c[2])
            rec()
            covered.difference_update(c[2]); chosen.pop()
            if limit and len(out) >= limit: return
    rec()
    return out
if __name__ == '__main__':
    from tb import valid
    for m in range(0, 4):
        for k in range(1, 8):
            bl = blocks(m, k, limit=2000)
            assert all(valid(m, b) for b in bl)
            print(m, k, len(bl))
