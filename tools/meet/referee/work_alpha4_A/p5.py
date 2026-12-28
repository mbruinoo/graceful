import random, re, subprocess, collections
from common import build
from words import words, canon
from build import parity
from sat import adj_of, alpha
def prop(n,E):
    a=adj_of(n,E); col=[None]*n; col[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in a[u]:
            if col[v] is None: col[v]=1-col[u]; st.append(v)
    par=[{len(a[v])&1 for v in range(n) if col[v]==c} for c in (0,1)]
    if any(len(p)!=1 for p in par) or par[0]==par[1]: return par[0]==par[1]==None
    odd=0 if par[0]=={1} else 1
    m=col.count(odd); return (m*(m-1)//2 - n*(n-1)//2)%2==1   # Brinkmann et al.: odd side size m, n nodes
def mine(n,E):
    a=adj_of(n,E); col=[None]*n; col[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in a[u]:
            if col[v] is None: col[v]=1-col[u]; st.append(v)
    deg=[len(a[v]) for v in range(n)]
    # sum over edges of (i+j) = sum deg*own; with one colour all even and the other all odd, mod 2 = (size l of odd colour)(l-1)/2
    for c in (0,1):
        if all(deg[v]%2==0 for v in range(n) if col[v]!=c) and all(deg[v]%2==1 for v in range(n) if col[v]==c):
            l=col.count(c); m=n-1
            return (m*(m-1)//2 - l*(l-1)//2)%2==1
    return False
# (a) all class words up to 18 nodes: property <=> some word of the tree is in the family
T={}
for N in range(3,19):
    for w in words('012abcde',N-2):
        m,E,_,_=build(w+'e',True); c=canon(adj_of(m,E))
        t=T.setdefault(c,[m,mine(m,E),False]); t[2]|=parity(w)
print("trees",len(T),"with property",sum(t[1] for t in T.values()),"disagree",sum(t[1]!=t[2] for t in T.values()))
# (b) 2000 family words of 28..40 nodes
rng=random.Random(5); S=set(); SZ={'e':1,'0':3,'a':3,'c':5}
while len(S)<2000:
    t=rng.choice([1,3,5,7,9,11,13])
    w=rng.choice('e0')+''.join(rng.choice('ac')+rng.choice('e0') for _ in range(t))
    if 28<=2+sum(SZ[c] for c in w)<=40: S.add(w)
bad=sum(not (mine(*build(w+'e',True)[:2]) and parity(w)) for w in S)
print("sample",len(S),"without property",bad)
