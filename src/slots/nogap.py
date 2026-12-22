# nogap.py N : trees (not rooted) on 7..N nodes without a line with a gap, from out/all.txt; prints degrees, diameter, whether balance forbids every root
import sys
from collections import defaultdict,Counter
def parse(s):
    par=[];st=[]
    for ch in s:
        if ch=='(':
            par.append(st[-1] if st else -1);st.append(len(par)-1)
        else: st.pop()
    return par
def adj(s):
    p=parse(s);a=[[] for _ in p]
    for i,x in enumerate(p):
        if x>=0:a[i].append(x);a[x].append(i)
    return a
def rooted(a,u,p=-1): return '('+''.join(sorted((rooted(a,w,u) for w in a[u] if w!=p),reverse=True))+')'
def far(a,u):
    d={u:0};q=[u]
    for x in q:
        for w in a[x]:
            if w not in d:d[w]=d[x]+1;q.append(w)
    return q[-1],d
def canon(a):
    x,_=far(a,0);y,d=far(a,x);D=d[y];_,e=far(a,y)
    mid=[u for u in range(len(a)) if d[u]+e[u]==D and d[u] in(D//2,(D+1)//2)]
    return max(rooted(a,m) for m in mid),D
if __name__=='__main__':
    N=int(sys.argv[1]);t={}
    for l in open('out/all.txt'):
        k,f,S,b,*_=l.split();n=k.count('(')
        if n>N: break
        if S!='0' and int(S)!=0: continue
        a=adj(k);c,D=canon(a);t.setdefault(c,[n,D,sorted((len(x) for x in a),reverse=True),0]);t[c][3]|=int(b)!=0
    for c,(n,D,dg,b) in t.items():
        print(n,D,'balance-ok' if b else 'BALANCE-NO',''.join(map(str,[x for x in dg if x>1])),c)
