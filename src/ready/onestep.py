# onestep.py < output of w3beam (FOUND tree slots): does another leaf (else a pair) come off with y still alone? Legal: v keeps 3, p no leaf without y.
# prints counts by first step that works; -o prints the trees with neither
import sys
from itertools import combinations
from collections import Counter
sys.path.insert(0,'src/w3'); from chk import par,tree
def ok(p,x,gone):
    keep=[i for i in range(len(p)) if i not in gone]; s={v:i for i,v in enumerate(sorted(x[i] for i in keep))}
    return sorted(abs(s[x[i]]-s[x[p[i]]]) for i in keep if i)==list(range(1,len(keep)))
def steps(t,x):
    p=par(t);n=len(p);k=Counter(p[1:]);y0=[i for i,c in enumerate(c for c in t if c in '([') if c=='['][0]
    assert x[0]==0 and sorted(x)==list(range(n)) and ok(p,x,())
    # y may be exchanged with a leaf alike; take every leaf on the same node, then alone
    ys=[i for i in range(1,n) if i not in k and p[i] and ok(p,x,(i,)) and (p[i]==p[y0] or tree(t.replace('[]','()'),i)==tree(t,None))]
    if not ys: return None
    lf=[i for i in range(1,n) if i not in k]; best='none'
    for y in ys:
        q=p[y]
        def legal(D): return k[0]-sum(p[z]==0 for z in D)>=3 and k[q]-1-sum(p[z]==q for z in D)>=1
        for z in lf:
            if z!=y and legal((z,)) and ok(p,x,(z,)) and ok(p,x,(y,z)): return 'leaf'
        for a,b in combinations([z for z in lf if z!=y],2):
            if legal((a,b)) and ok(p,x,(a,b)) and ok(p,x,(a,b,y)): best='pair 1 node' if p[a]==p[b] else 'pair 2 nodes'
    return best
if __name__=='__main__':
    C=Counter();S={}
    order=['leaf','pair 1 node','pair 2 nodes','none',None]
    for l in sys.stdin:
        w=l.split()
        if 'FOUND' not in w: C['open']+=1; S.setdefault([a for a in w if a[0]=='('][0],'open'); continue
        t=[a for a in w if a[0] in '(['][0]; x=[int(a) for a in w[w.index('FOUND')+1:]]
        n=len(par(t)); r=steps(t,x[-n:])
        if t not in S or S[t]=='open' or order.index(r)<order.index(S[t]): S[t]=r
    print(Counter(S.values()))
    if '-o' in sys.argv:
        for t,r in S.items():
            if r in('open','none',None): print(r,t)
