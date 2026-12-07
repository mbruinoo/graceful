import sys
from corona import placements, inserts, solve
def removable_leaves(a):
    m = len(a); deg = [0]*(m+1); 
    for d in range(1, m+1): deg[a[d-1]] += 1; deg[a[d-1]+d] += 1
    out = []
    for d in range(1, m+1):
        for v in (a[d-1], a[d-1]+d):
            if deg[v] != 1: continue
            if all(((a[f-1] < v < a[f-1]+f) == (f > d)) for f in range(1, m+1) if f != d): out.append(v)
    return out
def buildable(a):
    while len(a) > 1:
        R = removable_leaves(a)
        if not R: return False
        v = R[0]; m = len(a); b = [None]*(m-1)
        for d in range(1, m+1):
            lo, hi = a[d-1], a[d-1]+d
            if v in (lo, hi): continue
            lo2, hi2 = lo - (lo > v), hi - (hi > v); b[hi2-lo2-1] = lo2
        a = tuple(b)
    return True
def _main():
  n0 = int(sys.argv[1])
  for a in placements(n0):

    ok = solve(a, (1 << n0) - 1)
    E = [(a[d-1], a[d-1]+d) for d in range(1, n0)]
    print('OK ' if ok else 'BAD', 'buildable' if buildable(a) else 'stuck    ', E)

if __name__ == '__main__': _main()
