# checkjoin.py : the marked joining rule, line by line from the definitions (pieces to 6 nodes), then how often it gives the whole marked set (7 to 9 nodes)
from check import parse,rest
from itertools import permutations
from collections import defaultdict,Counter
import sys
names=defaultdict(list)
for l in open('out/s13.txt'):
    m=l.split()[0]
    if len(m)//2<=9: names[len(m)//2].append(m)
def lines(p):                        # places (side, place from outside); one single node: place 0
    n=len(p);col=[0]*n
    for u in range(1,n): col[u]=1-col[p[u]]
    A=[u for u in range(n) if not col[u]];B=[u for u in range(n) if col[u]]
    for x in permutations(range(len(A))):
        z=dict(zip(A,x))
        for y in permutations(range(len(B))):
            z.update(zip(B,y));
            if len({z[u]+z[p[u]] for u in range(1,n)})==n-1: yield dict(z)
def clean(p,z,y):                    # y comes off alone, from the definition: slots of the whole line, y out, lengths 1..n-2
    n=len(p);col=[0]*n
    for u in range(1,n): col[u]=1-col[p[u]]
    pos={u:(z[u] if col[u]==col[0] else n-1-z[u]) for u in range(n)};q=rest(pos,y)
    return sorted(abs(q[u]-q[p[u]]) for u in range(1,n) if u!=y)==list(range(1,n-1))
def side(p):
    c=[0]*len(p)
    for u in range(1,len(p)): c[u]=1-c[p[u]]
    return c
leaves=lambda p:[u for u in range(1,len(p)) if u not in p]
tot=bad=tested=0;L={}
P={m:parse(m)[0] for k in range(1,7) for m in names[k]};L={m:list(lines(P[m])) for m in P}
for X in P:
    for C in P:
        if len(P[X])+len(P[C])>9: continue
        pX,pC=P[X],P[C];cX,cC=side(pX),side(pC);fX=cX.count(0);gX=len(pX)-fX;fC=cC.count(0);nX=len(pX);p=pX+[0]+[u+nX for u in pC[1:]]
        for zx in L[X]:
            for zc in L[C]:
                if fX-1-zx[0]!=zc[0]: continue
                z=dict(zx)
                for u in range(len(pC)): z[u+nX]=zc[u]+(gX if cC[u]==0 else fX)    # C goes into the gap, its root's side opposite b
                tot+=1;c=side(p);n=len(p);bad+=sorted(z[u]+z[p[u]] for u in range(1,n))!=list(range(n-1)) or z[0]!=zx[0]
                for y in leaves(pX): say=clean(pX,zx,y) and (cX[y]==1 or zx[y]<zx[0]);tested+=1;bad+=say!=clean(p,z,y)
                for y in leaves(pC): say=clean(pC,zc,y) and (cC[y]==1 or zc[y]>zc[0]);tested+=1;bad+=say!=clean(p,z,y+nX)
print('joined lines',tot,'leaves tested',tested,'rule wrong',bad)
# how often the rule gives the whole marked set: M = slots with y coming off alone, O = the same with y not between the root and the gap
def canon(p,u=0,mark=None):
    return '('+('*' if u==mark else '')+''.join(sorted(canon(p,w,mark) for w in range(1,len(p)) if p[w]==u))+')'
def sub(p,b,drop=None):              # branch at b without the branch at drop, renumbered; map back
    o=[b]
    for u in o: o+=[w for w in range(1,len(p)) if p[w]==u and w!=drop]
    ix={u:i for i,u in enumerate(o)};return [-1]+[ix[p[u]] for u in o[1:]],o
S={};M={};O={}
def fill(p):
    k=canon(p)
    if k in S: return
    c=side(p);S[k]=set();lv=leaves(p);R=[(set(),set()) for _ in lv]
    for z in lines(p):
        S[k].add(z[0])
        for (a,b),y in zip(R,lv):
            if clean(p,z,y):
                a.add(z[0])
                if c[y]==1 or z[y]<z[0]: b.add(z[0])
    for (a,b),y in zip(R,lv):
        q=canon(p,0,y);M[q]=M.get(q,set())|a;O[q]=O.get(q,set())|b
for k in range(1,10):
    for m in names[k]: fill(parse(m)[0])
for n in range(5,10):
    q=Counter()
    for m in names[n]:
        p=parse(m)[0];f=side(p).count(0);done=set()
        for y in leaves(p):
            key=canon(p,0,y)
            if key in done: continue
            done.add(key);got=set()
            for c in [w for w in range(1,n) if p[w]==0]:
                X,oX=sub(p,0,c);C,oC=sub(p,c);fX=side(X).count(0);fC=side(C).count(0)
                if y in oX: g={t for t in O[canon(X,0,oX.index(y))] if fX-1-t in S[canon(C)]}
                elif y==c: g={fX-1} if fX-1 in S[canon(X)] else set()
                else: g={fX-1-d for d in S[canon(X)] if fC-1-d in O[canon(C,0,oC.index(y))] or (side(C)[oC.index(y)]==1 and d in M[canon(C,0,oC.index(y))])}   # inside for y = outside after turning C round
                got|=g|{f-1-t for t in g}
            assert got<=M[key],(m,y,got,M[key]);q['marked branches']+=1;q['whole set']+=got==M[key];q['slots']+=len(M[key]);q['given']+=len(got)
            r=sum(1 for w in p if w==0);q['root 2+']+=r>1;q['root 2+ whole']+=r>1 and got==M[key]
    print(n,dict(q))
