"""trail.py: what happens to OTHER comb gaps when a move is made at comb gap h (L or D0)."""
import sys, collections, pl
from comb import comb_type
M = int(sys.argv[1])
cnt = collections.Counter()
for m in range(2, M + 1):
    for lo in pl.placements(m):
        G = {g: comb_type(lo, g) for g in range(0, m + 2)}
        G = {g: t for g, t in G.items() if t}
        moves = [(g, None, t, nlo, 1) for g, t, nlo in pl.L_moves(lo)] + \
                [(g1, g2, (tx, ty), nlo, 2) for g1, g2, tx, ty, nlo in pl.D_moves(lo, maxmu=0)]
        for h, _, recv, nlo, k in moves:
            rh, sh_ = G[h]
            for g, (r, s) in G.items():
                if g == h: continue
                ng = g if g < h else g + k
                t = comb_type(nlo, ng)
                # does new bracket(s) cross ng?  classify by side and whether r <= rh etc.
                key = ('L' if k == 1 else 'D0', 'far' if abs(g - h) > 1 else 'near',
                       'g<h' if g < h else 'g>h', 'r<=rh' if r <= rh else 'r>rh', 'comb' if t else 'NOT')
                cnt[key] += 1
for kk, v in sorted(cnt.items()): print(v, kk)
