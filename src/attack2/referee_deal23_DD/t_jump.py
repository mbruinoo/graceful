import sys, itertools
from collections import Counter
MAXD=int(sys.argv[1]) if len(sys.argv)>1 else 11
JM={0:{()}}
for d in range(1,MAXD+1):
    s=set()
    for line in open('je_%d.txt'%d):
        s.add(tuple(sorted(map(int,line.split()))))
    JM[d]=s
    print('D',d,len(s))
def isj(X):
    X=tuple(sorted(X)); D=len(X)
    return D<=MAXD and X in JM[D]
# 1 criterion
bad=0;n=0
for a in range(1,2*MAXD+3):
    for e in range(1,MAXD//2+1):
        X=[a]*e+[-a]*e
        n+=1
        if isj(X)!=(e%a==0): bad+=1; print('criterion FAIL',a,e)
print('criterion tested',n,'bad',bad)
# 2 comb lemma: partitions
def partitions(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
bad=0;n=0
for v in range(1,MAXD):
    for ws in partitions(v):
        pools=[sorted(JM[w-1]) for w in ws]
        for Ys in itertools.product(*pools):
            X=[v]+[-w for w in ws]+[y for Y in Ys for y in Y]
            n+=1
            if not isj(X): bad+=1; print('comb FAIL',v,ws,Ys)
            if not isj([-x for x in X]): bad+=1; print('combneg FAIL',v,ws,Ys)
print('comb tested',n,'bad',bad)
# 3 rotation
bad=0
for p in range(1,MAXD):
    for q in range(1,MAXD-p+1):
        if not isj([p]*q+[-q]*p): bad+=1; print('rot FAIL',p,q)
print('rotation bad',bad)
# 4 Lemma Z exhaustive over minimal atoms with span<=MAXD
def minimal(c):  # c: dict value->count, zero-sum assumed
    vals=sorted(c)
    for sub in itertools.product(*[range(c[v]+1) for v in vals]):
        if sum(sub)==0 or sum(s*v for s,v in zip(sub,vals))!=0: continue
        if all(s==c[v] for s,v in zip(sub,vals)): continue
        return False
    return True
atoms=0;bad=0
for P in range(1,MAXD):
    for N in range(1,MAXD-P+1):
        vals=list(range(1,P+1))+[-i for i in range(1,N+1)]
        # multisets, size <= P+N, sum 0, must include P and -N
        def gen(i,left,cur,s):
            if i==len(vals):
                yield list(cur),s; return
            for k in range(left+1):
                cur.append(k)
                yield from gen(i+1,left-k,cur,s+k*vals[i])
                cur.pop()
        for cs,s in gen(0,P+N,[],0):
            if s!=0: continue
            c={v:k for v,k in zip(vals,cs) if k}
            if P not in c or -N not in c: continue
            if not minimal(c): continue
            A=[v for v,k in c.items() for _ in range(k)]
            z=(P+N)-len(A)
            atoms+=1
            if z<0 or not isj(A+[0]*z): bad+=1; print('Z FAIL',A,z)
print('Lemma Z atoms tested',atoms,'bad',bad)
# 5 Conjecture IS
bad=0;n=0
for D in range(1,MAXD+1):
    for a in range(0,D):
        for b in range(0,D):
            if a+b==0 and D>0:
                continue
            vals=list(range(-a,b+1))
            # multisets of size D covering all nonzero vals (0 free)
            nz=[v for v in vals if v!=0]
            if len(nz)>D: continue
            rest=D-len(nz)
            for extra in itertools.combinations_with_replacement(vals,rest):
                X=nz+list(extra)
                if sum(X)!=0: continue
                n+=1
                if not isj(X): bad+=1; print('IS FAIL',sorted(X))
print('IS tested',n,'bad',bad)
print('control {±1,±5,±5} D=6 jump?',isj([1,-1,5,-5,5,-5]))
