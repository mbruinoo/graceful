"""INNER4, section 6: the sizes for t below T1. Prints the least n for which Lemmas 2 and 3 settle every t < T1. All bounds are the ones printed in the text."""
import sys
def small(m): return m//3+(m%3>0) if m else 0
rich=lambda n:(2*n+1)//3                  # most nodes on one side of a piece with n nodes
B=34; b=rich(B)                           # Lemma 3 and Lemma 2: B has at most 34 nodes, at most 23 on a side
def need(k): return 3*k+1                 # a piece with this many nodes has at least k on each side: (n-1)/3 >= k
def thr(m): return max(4,26*m//100-3)
def one(t):
    M=3*t+1                               # M has at most t nodes on v's side
    mu=thr(M)
    L=max((B-1)+M+need(mu+2+b),(B-1)+need(b+1))       # Lemma 3 applies if both sides of v's step have at least L nodes: X' answers mu+1+b, or (layout U) a depth in B
    X=L-1                                 # otherwise one side has at most L-1 nodes: Lemma 2, layout L0 or U
    if t<=27: Y=need(max(mu+2+b,b)+rich(X))           # the side of the cut M|Y is given: y >= mu+2+b_l+x_l
    else: Y=X+B+2*(mu+2)-1                            # the side l may be chosen: y_(other)-b_l-x_l >= mu+2 for one l, as soon as |Y|-|B|-|X| >= 2(mu+2)-1
    return L,X+B+M+Y
T1=int(sys.argv[1]) if len(sys.argv)>1 else 900
r=[one(t) for t in range(T1)]; print('t < %d: L <= %d, every n >= %d is enough'%(T1,max(x[0] for x in r),max(x[1] for x in r)))
