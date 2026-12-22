#!/usr/bin/env python3
"""two.py : legs hung on one node q together.  For which t (slots behind q) is there a filling?  Exhaustive in fill.cpp, at most 12 new nodes.
  python3 two.py [K]       all sets of 2..K bare legs"""
import sys
from itertools import combinations_with_replacement as cw,permutations
from e2e import fill
def par(ls):
    p=[0];k=1
    for l in ls:
        for i in range(l): p.append(0 if i==0 else k-1);k+=1
    return p
def ts(ls,al):
    M=sum(ls);z=[0]*(M+1);r=[]
    for t in range(0,M+1):
        c=fill(par(ls),t,al,z,z,[0]*16,lim=2*10**7)[0]
        r.append('y' if c>=0 else '.' if c==-1 else '?')
    return ''.join(r).rstrip('.')
def rooted(n,_m={1:[()]}):                       # rooted trees as nested tuples
    if n in _m: return _m[n]
    def forests(k,mx):
        if k==0: yield ();return
        for a in range(min(k,mx),0,-1):
            for t in rooted(a):
                for f in forests(k-a,a):
                    if not f or len(str(f[0]))<len(str(t)) or f[0]<=t: yield (t,)+f
    _m[n]=sorted({tuple(sorted(f,key=str)) for f in forests(n-1,n-1)},key=str);return _m[n]
def parT(ts_):
    p=[0]
    def go(t,q):
        p.append(q);i=len(p)-1
        for c in t: go(c,i)
    for t in ts_: go(t,0)
    return p
def branches(M):
    from collections import Counter
    H=Counter();bad=[]
    for a in range(1,M//2+1):
        for A in rooted(a):
            for B in rooted(M-a):
                if a*2==M and str(A)>str(B): continue
                p=parT((A,B));z=[0]*(M+1);x=''.join('y' if (c:=fill(p,t,0,z,z,[0]*16,lim=3*10**6)[0])>=0 else '.' if c==-1 else '?' for t in range(M-1))
                H[x]+=1
                if '?' in x or '.' in x[:M//2]: bad.append((x,A,B))
    print('M',M,'pairs',sum(H.values()),'fit for every t to M-2:',H['y'*(M-1)],'for every t below M/2:',sum(v for k,v in H.items() if '.' not in k[:M//2] and '?' not in k[:M//2]),*bad[:4],flush=True)
def worth():
    import json
    from collections import Counter
    for f in ('rnd26_12_all3','rnd30_12_all3','rnd50_12_all3','rnd100_12_all3','rnd200_12_all3'):
        H=Counter()
        for d in json.load(open('out/%s.json'%f)):
            if d['r']=='ok': continue
            H[d['cls']]+=1
            if d['cls']!='v, no order fits': continue
            br=[(m,F) for m,_,F in d['info']['branches']];n=len(br);T=d['name'];ok=False
            for i in range(n):                    # the last two together, the others one by one before
                for j in range(i):
                    R=[br[k] for k in range(n) if k not in(i,j)]
                    for o in permutations(R[:7]):
                        t=0;g=True
                        for m,F in o: g=g and t<F;t+=m-F
                        if g and t<=br[i][0]+br[j][0]-2: ok=True
            H['repaired by the last two at once']+=ok
        print(f,dict(H))
def big(M,lim=3*10**8):
    import ctypes
    from e2e import D
    I=ctypes.c_int;L=ctypes.CDLL(D+'/out/fill40.so');n=M+1;bad=[];c=0
    for a in range(2,M//2+1):
        for t in range(M-1):
            o=(I*n)();r=L.fill(M,t,(I*n)(*par((a,M-a))),0,(I*n)(),(I*n)(),(I*16)(),25,ctypes.c_long(lim),1+a+t,o);c+=1
            if r<0: bad.append((a,M-a,t,'none' if r==-1 else 'not finished'));continue
            x=[0]+[o[i]for i in range(1,n)];p=par((a,M-a));assert sorted(x[1:])==list(range(t+1,t+M+1)) and sorted(abs(x[i]-x[p[i]]) for i in range(1,n))==list(range(1,n))
    print('M',M,'cases (a, b, t)',c,'without a filling or not finished:',bad,flush=True)
if __name__=='__main__' and sys.argv[1:2]==['big']: big(int(sys.argv[2]))
elif __name__=='__main__' and sys.argv[1:2]==['br']: branches(int(sys.argv[2]))
elif __name__=='__main__' and sys.argv[1:2]==['worth']: worth()
elif __name__=='__main__':
    for k in range(1,int(sys.argv[1])+1 if len(sys.argv)>1 else 3):
        for ls in cw(range(2,12),k):
            if sum(ls)<=12: print(ls,'odd',sum((l+1)//2 for l in ls),'even',sum(l//2 for l in ls),'| throat',ts(ls,1),'| any',ts(ls,0),flush=True)
