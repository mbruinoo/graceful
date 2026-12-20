"""Exhaustive look at shift-closed graphs on M vertices (t_d in 0..M-d for d=1..M-1).
python3 explore.py M : realised degree sequences, nonincreasing graphical ones covered?,
smallest non-monotone graphical sequence with no shift-closed realisation, fibre sizes."""
import sys, itertools
from collections import defaultdict
def eg(b):
    s=sorted(b,reverse=True)
    if sum(s)%2: return False
    n=len(s)
    for k in range(1,n+1):
        if sum(s[:k])>k*(k-1)+sum(min(x,k) for x in s[k:]): return False
    return True
def deg(t,M):
    b=[0]*M
    for d in range(1,M):
        for i in range(t[d-1]):
            b[i]+=1; b[i+d]+=1
    return tuple(b)
def realised(M):
    R=defaultdict(list)
    for t in itertools.product(*[range(M-d+1) for d in range(1,M)]):
        R[deg(t,M)].append(t)
    return R
if __name__=='__main__':
    for M in range(2,int(sys.argv[1])+1):
        R=realised(M)
        mono=[b for b in itertools.product(range(M),repeat=M) if all(b[i]>=b[i+1] for i in range(M-1)) and eg(b)]
        miss=[b for b in mono if b not in R]
        allg=[b for b in itertools.product(range(M),repeat=M) if eg(b)]
        nonmiss=[b for b in allg if b not in R]
        fib=[len(R[b]) for b in mono if b in R]
        print(M,'shiftclosed graphs',sum(len(v) for v in R.values()),'distinct seqs',len(R),
              'noninc graphical',len(mono),'missed',len(miss),
              '| all graphical (any order)',len(allg),'not realised',len(nonmiss),
              'first',nonmiss[:3],'| fibre max',max(fib),'fibre=1',sum(1 for f in fib if f==1))
