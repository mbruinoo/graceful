import sys
sys.dont_write_bytecode = True
def valid(legs, m):
    k = len(legs)
    labs = []; lens = []
    for (x1,x2,x3) in legs:
        L1, L2, L3 = x1, abs(x1-x2), abs(x2-x3)
        if not (L1 > L2 > L3): return False
        labs += [x1,x2,x3]; lens += [L1,L2,L3]
    tgt = list(range(m+1, m+3*k+1))
    return sorted(labs) == tgt and sorted(lens) == tgt
def cp(m):
    n = 2*m+1; sols = []
    def rec(i, used, sums, perm):
        if i > n: sols.append(tuple(perm)); return
        for s in range(1, n+1):
            if s in used: continue
            t = i+s
            if t < m+2 or t > 3*m+2 or t in sums: continue
            used.add(s); sums.add(t); perm.append(s)
            rec(i+1, used, sums, perm)
            perm.pop(); used.discard(s); sums.discard(t)
    rec(1, set(), set(), [])
    return sols
def block_from(m, sig, tau):
    n = 2*m+1
    return [(4*m+1+i+tau[i-1], m+i, 2*m+i+sig[i-1]) for i in range(1, n+1)]
def read_blocks(fn):
    out = []
    for line in open(fn):
        v = list(map(int, line.split()))
        out.append([tuple(v[j:j+3]) for j in range(0, len(v), 3)])
    return out
def dtype(x1,x2,x3):
    return ('u' if x2 > x1 else 'd') + ('u' if x3 > x2 else 'd')
def F2(m):
    L=[]
    for i in range(1,m+1): L.append((6*m+8-i, m+i, 3*m+3+2*i))
    L.append((5*m+7, 2*m+1, 5*m+6))
    L.append((3*m+4, 2*m+2, 3*m+3))
    for j in range(1,m): L.append((7*m+7-j, 2*m+2+j, 3*m+4+2*j))
    L.append((5*m+5, 3*m+2, 5*m+4))
    return L
