# centre0.py top : spiders with a legs of 2 and b legs of 3, a + b even, b >= 2, at most top edges: is there a graceful labelling with the centre on 0?  Longest arc first.
import sys
sys.setrecursionlimit(10000)
def solve(a, b):
    n = 2*a+3*b; full = (1 << (n+1))-1
    def go(used, L, a, b):               # place the leg that carries the longest unused length L (bit set), any leg, any position
        if not (a or b): return []
        d = L.bit_length()-1
        def legs(k):
            for x in range(1, n+1):
                if used >> x & 1 or not L >> x & 1: continue
                for y in range(1, n+1):
                    if used >> y & 1 or y == x: continue
                    e = abs(x-y)
                    if e == x or not L >> e & 1: continue
                    if k == 2:
                        if d in (x, e): yield (x, y)
                        continue
                    for z in ([y-d, y+d] if d not in (x, e) else range(1, n+1)):
                        if z < 1 or z > n or used >> z & 1 or z in (x, y): continue
                        f = abs(y-z)
                        if f in (x, e) or not L >> f & 1: continue
                        yield (x, y, z)
        for k, c in ((2, a), (3, b)):
            if c:
                for l in legs(k):
                    u = used; m = L; p = 0
                    for x in l: u |= 1 << x; m &= ~(1 << abs(x-p)); p = x
                    r = go(u, m, a-(k == 2), b-(k == 3))
                    if r is not None: return [l]+r
        return None
    return go(1, full & ~1, a, b)
top = int(sys.argv[1]); no = []; N = 0
for b in range(2, top//3+1):
    for a in range(0, (top-3*b)//2+1):
        if (a+b) % 2 == 0:
            r = solve(a, b); N += 1
            if r is None: no.append((a, b)); continue
            lab = sorted(x for l in r for x in l); le = sorted(abs(x-y) for l in r for x, y in zip((0,)+l, l)); assert lab == le == list(range(1, 2*a+3*b+1))
print('a + b even, b >= 2, to', top, 'edges:', N, 'spiders, none with the centre on 0:', no)
