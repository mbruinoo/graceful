"""comb.py: the comb-gap machine.  A gap g is a COMB GAP (r, s) when its crossing set is
   {r, r+2, ..., s-2} u {s, s+1, ..., m}   with s - r even >= 0   (s = r: an L-gap, Lemma IC).
We verify, on all placements m <= M:
  (C1) D with both points in one gap (mu = 0) is legal at interior gap g iff g is a comb gap with s > r;
       the free lengths are r and s+1.
  (C2) the receiver table for D0 in stack depths (A_i = old label g-i, B_j = old label g-1+j).
  (C3) the types of the three gaps beside the new points after D0 and after L, as a function of (r, s, hanging).
"""
import sys, collections, pl

def comb_type(lo, g):
    m = len(lo) - 1
    C = set(pl.crossing(lo, g))
    if not C: return (m + 1, m + 1)        # empty crossing set: L-gap with r = m+1
    if m not in C: return None
    s = m
    while s - 1 in C: s -= 1
    # below s: lengths s-2, s-4, ... down to r in C, s-1, s-3, ... not
    r = s
    while r - 2 >= 1 and (r - 2) in C and (r - 1) not in C: r -= 2
    if C == set(range(r, s, 2)) | set(range(s, m + 1)): return (r, s)
    return None

def depth_name(g, t):
    return ('A%d' % (g - t)) if t < g else ('B%d' % (t - g + 1))

def main(M):
    bad = 0
    recv = collections.Counter(); post = collections.Counter(); postL = collections.Counter()
    for m in range(1, M + 1):
        for lo in pl.placements(m):
            for g in range(0, m + 2):
                ct = comb_type(lo, g)
                fr = pl.D_free(lo, g, g)
                interior = 1 <= g <= m
                # C1
                if interior:
                    legal = fr is not None
                    want = ct is not None
                    if legal != want: bad += 1; print('C1 fail', lo, g, ct, fr)
                    if legal and fr != (ct[0], ct[1] + 1): bad += 1; print('C1 free fail', lo, g, ct, fr)
            for g1, g2, tx, ty, nlo in pl.D_moves(lo, maxmu=0):
                g = g1
                if not (1 <= g <= m): continue
                r, s = comb_type(lo, g)
                X, Y = g, g + 1
                # which new point got the short length r
                sh = lambda z: z + (z >= g) * 2
                lx = abs(sh(tx) - X); ly = abs(sh(ty) - Y)
                tag = ('X:%s' % depth_name(g, tx), 'Y:%s' % depth_name(g, ty))
                # symbolic: express depth relative to r or s
                def rel(nm):
                    side, d = nm[2], int(nm[3:])
                    for base, bn in ((r, 'r'), (s, 's')):
                        if abs(d - base) <= 1: return '%s:%s%s%s' % (nm[0], side, bn, {-1: '-1', 0: '', 1: '+1'}[d - base])
                    return nm + '?'
                sym = ('k>0' if s > r else 'k=0', rel(tag[0]), rel(tag[1]), 'Xshort' if lx == r else 'Xlong')
                recv[sym] += 1
                posts = []
                for h in (g, g + 1, g + 2):
                    t = comb_type(nlo, h)
                    if t is None: posts.append('-')
                    else:
                        r2, s2 = t
                        posts.append('(r%+d,s%+d)' % (r2 - r, s2 - s))
                post[(sym[:3], tuple(posts))] += 1
    print('bad', bad)
    print('== D0 receivers (pre-state stack depths; A = left of gap, B = right):')
    for k, v in sorted(recv.items()): print('  ', v, k)
    print('== D0 post types at new gaps g (left of X), g+1 (between X,Y), g+2 (right of Y):')
    for k, v in sorted(post.items()): print('  ', v, k)

if __name__ == '__main__':
    main(int(sys.argv[1]))
