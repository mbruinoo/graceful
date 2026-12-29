# the three conditions at their exact limits, one junction, both branches end stretches, and a branch that is itself a junction
from pos import *
from check import W
def holes(S, B, w=W//4):
    X = J(S, B, w); a = pos(X, W//80, W//80, {}, False)
    return [(round(l/W, 2), round((r-l)/W, 2)) for l, r in gaps(a, X.size)]
def inner(size): return J(Leaf((size-W)*4//9), Leaf(size-W-(size-W)*4//9), W)     # its own parent stretch is the longer one
for s in (100*W, 333*W, 10**4*W):
    for B in (s+6*W, int(1.5*s)-6*W): print('end+end', s//W, B/W, holes(Leaf(s), Leaf(B)))
    for B in (s+6*W, 2*s-10*W): print('junction+junction', s//W*3, holes(inner(3*s), inner(3*s + (B-s))), )
    print('end S + junction B', holes(Leaf(3*s), inner(int(4.5*s)-6*W)), 'junction S + end B', holes(inner(3*s), Leaf(6*s-10*W)))
