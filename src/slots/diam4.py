# diam4.py N : every tree on 7..N nodes: does "diameter 4 and not a caterpillar" imply no line with a gap; what else has none
import sys
from collections import Counter
from nogap import adj,canon
N=int(sys.argv[1]);seen={};
for l in open('out/all.txt'):
    k,f,S,*_=l.split();n=k.count('(')
    if n>N: break
    if n<7: continue
    a=adj(k);c,D=canon(a)
    if c in seen: continue
    core=[u for u in range(n) if len(a[u])>1];cat=all(sum(len(a[w])>1 for w in a[u])<=2 for u in core)
    seen[c]=(n,D,cat,int(S)==0)
t=Counter(seen.values())
for n in range(7,N+1):
    print(n,'diam 4 not caterpillar: no gap',sum(v for k,v in t.items() if k[0]==n and k[1]==4 and not k[2] and k[3]),'with gap',sum(v for k,v in t.items() if k[0]==n and k[1]==4 and not k[2] and not k[3]),'| other trees without',{d:sum(v for k,v in t.items() if k[0]==n and k[1]==d and k[3]) for d in range(5,10)},'of',{d:sum(v for k,v in t.items() if k[0]==n and k[1]==d) for d in range(5,10)})
