"""Enumerate all graceful lines on m dots: bracket sets on slots 0..m-1 with lengths 1..m-1 once each,
forming a tree. A line is a tuple of (a,b) with a<b, indexed by length (entry d-1 has length d)."""
import sys
def lines(m):
    par = list(range(m))
    def find(x):
        while par[x] != x: x = par[x]
        return x
    out = []
    br = [None]*(m)
    def rec(d):
        if d == 0:
            out.append(tuple(br[1:])); return
        for a in range(0, m-d):
            b = a+d
            ra, rb = find(a), find(b)
            if ra == rb: continue
            par[ra] = rb
            br[d] = (a, b)
            rec(d-1)
            par[ra] = ra
    rec(m-1)
    return out

def cross(br, x):
    return [i for i,(a,b) in enumerate(br) if a < x < b]

def degrees(br, m):
    deg = [0]*m
    for a,b in br: deg[a]+=1; deg[b]+=1
    return deg

def remove(br, m, xs):
    """remove slots xs (leaves) and their brackets; return new bracket list (unsorted by length) on m-len(xs) slots"""
    xs = sorted(xs)
    def sh(p): return p - sum(1 for x in xs if x < p)
    nb = [(sh(a), sh(b)) for a,b in br if a not in xs and b not in xs]
    return nb

def graceful(nb, mm):
    ls = sorted(b-a for a,b in nb)
    return ls == list(range(1, mm))

def single_peels(br, m):
    deg = degrees(br, m); res = []
    for x in range(m):
        if deg[x] == 1:
            nb = remove(br, m, [x])
            if graceful(nb, m-1): res.append(x)
    return res

def double_peels(br, m):
    deg = degrees(br, m); res = []
    L = [x for x in range(m) if deg[x]==1]
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            nb = remove(br, m, [L[i], L[j]])
            if graceful(nb, m-2): res.append((L[i], L[j]))
    return res
if __name__ == "__main__":
    for m in range(2, int(sys.argv[1])+1):
        print(m, len(lines(m)))
