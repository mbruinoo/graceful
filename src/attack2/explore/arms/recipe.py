# Explicit band labellings.  Usage: python3 recipe.py NAME s k1 k2 [step]
import sys
from verify import check
def band(beta, s, k, p, q, seq):
    # seq: list over band positions of ('B', b) or ('T', tau); returns labelling of F(beta,s,k)
    m = beta + k + s * k; lab = {'c': 0}; E = []; arms = {}
    for b in range(1, p + 1): lab[('N', 'B', b)] = b
    for t in range(1, q + 1): lab[('N', 'T', t)] = m - q + t
    for v in list(lab):
        if v != 'c': E.append(('c', v))
    leaves = []
    for i, (t, x) in enumerate(seq, 1):
        v = ('L', i); lab[v] = p + i; E.append((('N', t, x), v)); leaves.append(v)
    return lab, E, leaves
def twocopies(s, k):
    # beta = 1, k = 2p+1 odd, top arms T_1..T_{p+1}, top label T_{p+2} = centre leaf; s copies of the block
    assert k % 2 == 1; p = (k - 1) // 2; w = p + 1
    blk = [('T', t) for t in range(w, 0, -1)] + [('B', b) for b in range(p, 0, -1)]
    return band(1, s, k, p, w + 1, blk * s)
R = {'twocopies': twocopies}
if __name__ == '__main__':
    name, s, k1, k2 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    st = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    for k in range(k1, k2 + 1, st):
        try: lab, E, L = R[name](s, k); res = check(lab, E, L, 1, s, k)
        except AssertionError as e: res = 'FAIL ' + str(e)
        print(name, 's=%d k=%d' % (s, k), res, flush=True)

def general(beta, s, k):
    """F(beta,s,k), beta >= 1, k >= 1: odd core k0 (= k or k-1) by twocopies, then Theorem G graft at c (label 0):
    beta-1 centre leaves at the top, then (k even) arm u at the top and its s leaves at the bottom."""
    k0 = k if k % 2 else k - 1
    lab, E, L = twocopies(s, k0); m = len(E)
    for i in range(beta - 1): m += 1; lab[('X', i)] = m; E.append(('c', ('X', i)))
    if k % 2 == 0:
        m += 1; lab['u'] = m; E.append(('c', 'u'))
        for v in lab: lab[v] += s
        for i in range(s): lab[('U', i)] = s - 1 - i; E.append(('u', ('U', i))); L.append(('U', i))
    return lab, E, L
