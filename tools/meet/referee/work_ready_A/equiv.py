"""Section 3-4: 'L' ready at p, z comes off L', L'-z ready at p (through ANY gap)' against 'some line of T from which y and z both come off alone'.
All graceful lines of all trees on m <= M nodes, every p that is no leaf before and after."""
from base import *
import sys
from collections import Counter,defaultdict
from multiprocessing import Pool
M=int(sys.argv[1])
def lines(m,first=None):
    def rec(d,E,comp):
        if d==0: yield list(E); return
        for a in range(m-d):
            b=a+d
            if comp[a]==comp[b]: continue
            yield from rec(d-1,E+[(a,b)],[comp[a] if c==comp[b] else c for c in comp])
    yield from rec(m-1,[],list(range(m)))
def gaps(pos,E,p):
    """all ways to put a new leaf y on p: list of new positions (gap g = before slot g, g=0..m), by trying each"""
    m=len(pos); out=[]
    for g in range(m+1):
        q={n:x+(x>=g) for n,x in pos.items()}; q['y']=g
        F=E+[(p,'y')]
        if len({length(q,e) for e in F})==m: out.append((g,q,F))
    return out
def job(m):
    C=Counter(); bad=None
    for E in lines(m):
        pos={i:i for i in range(m)}; nb=defaultdict(list)
        for a,b in E: nb[a].append(b); nb[b].append(a)
        lf=[x for x in range(m) if len(nb[x])==1]; cz=[z for z in lf if clean(pos,E,{z})]
        for p in range(m):
            if len(nb[p])<2: continue
            G=gaps(pos,E,p)
            if not G: continue
            for z in cz:
                if nb[z][0]==p and len(nb[p])==2: continue
                q,F=remove(pos,E,{z}); G2=gaps(q,F,p)
                C['L ready, z off']+=1
                if not G2: C['  readiness lost']+=1; continue
                C['  L-z ready']+=1
                if any(clean(a,b,{z}) for _,a,b in G): continue
                C['  no common line above L']+=1
                if bad is None: bad=(E,p,z,[g for g,_,_ in G],[g for g,_,_ in G2])
    return m,C,bad
if __name__=='__main__':
    with Pool(4) as po:
        for m,C,bad in po.imap(job,range(4,M+1)): print(m,dict(C),'smallest without a common line:',bad)
