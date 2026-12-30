# the share of root places built, and the longest run missed, for several shapes
import sys, random
from chain import *

def E(x): return Leaf(x)
def shapes(U, r=40):
    """U: size of the biggest end stretches, in units of the smallest parent stretch"""
    X, Y = U, U*7//10
    pair = lambda v: J(E(X), E(Y), v)
    c0 = E(U)
    c1 = J(E(U//r), c0, 1)
    c2 = J(E(U//(8*r)), J(E(U//r), c0, 8), 1)
    c3 = J(E(U//(64*r)), J(E(U//(8*r)), J(E(U//r), c0, 64), 8), 1)
    p1 = J(E(U//r), pair(8), 1)
    p2 = J(E(U//(8*r)), J(E(U//r), pair(64), 8), 1)
    q = J(pair(64), J(E(X*9//10), E(Y*9//10), 64), 8)
    b1 = J(E(U//r), q, 1)
    b2 = J(E(U//(8*r)), J(E(U//r), J(pair(512), J(E(X*9//10), E(Y*9//10), 512), 64), 8), 1)
    eq = lambda s, v, k: E(s) if k == 0 else J(eq(s, 8*v, k-1), eq(s, 8*v, k-1), v)
    bad = J(E(U//r), eq(U, 8, 3), 1)
    return [('end stretch alone under one S', c1), ('two S above an end stretch', c2), ('three S above an end stretch', c3),
            ('one S above (X,Y)', p1), ('two S above (X,Y)', p2), ('one S above ((X,Y),(X,Y))', b1),
            ('two S above ((X,Y),(X,Y))', b2), ('control: one S above 8 equal stretches', bad)]

def run(U, n, seed, r=40):
    rng = random.Random(seed)
    for name, N in shapes(U, r):
        zs = [Q(rng.randrange(1, int(N.size)*7), 7) for _ in range(n)]
        miss, how = [], {}
        for z in zs:
            used = []
            if first(N, z, used) is None: miss.append(z)
            else: how[used[-1]] = how.get(used[-1], 0) + 1
        print('%-42s %3d of %3d places built; %s; missed at %s' % (name, n - len(miss), n, how,
              sorted(round(float(z/N.size), 3) for z in miss)[:8]), flush=True)

if __name__ == '__main__':
    for r in map(int, sys.argv[3:]):
        print('--- the lowest S is 1/%d of the biggest end stretch; each S above is an eighth of the one below' % r)
        run(int(sys.argv[1]), int(sys.argv[2]), 1, r)
