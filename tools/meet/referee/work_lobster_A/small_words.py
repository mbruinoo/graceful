"""all words of spine nodes that each carry an arm, by number of nodes"""
from collections import defaultdict
N=20
def parts(t,mn=1):   # multisets of arm sizes with total nodes t (arm of a leaves = a+1 nodes)
    if t==0:yield ();return
    for a in range(mn,t):
        for r in parts(t-a-1,a):yield (a,)+r
nodes=defaultdict(list)
for t in range(2,N+1):
    for p in parts(t):
        for K in range(N-t):nodes[t+K+1].append((K,p))
def words(n,s):
    if s==0:
        if n==0:yield []
        return
    for t in range(3,n-3*(s-1)+1):
        for x in nodes[t]:
            for r in words(n-t,s-1):yield [x]+r
