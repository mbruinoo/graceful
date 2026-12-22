# rules.py : tests of the rules argued in WRITEUP.md against the exact tables (all branches to 13 nodes; marked ones to 12)
from feat2 import par
from collections import Counter,defaultdict
def kids(m):
    r=[];d=0;s=1
    for i,c in enumerate(m[1:-1],1):
        if c=='*': continue
        if c=='(':
            if d==0: s=i
            d+=1
        else:
            d-=1
            if d==0: r.append(m[s:i+1])
    return r
key=lambda m: m if m.count('(')<2 and '*' not in m else '('+('*' if m[1]=='*' else '')+''.join(sorted(key(x) for x in kids(m)))+')'
S={};F={}
for l in open('out/s13.txt'):
    m,f,s,b,j=l.split();k=key(m);S[k]=int(s);F[k]=int(f)
size=lambda m:m.count('(');full=lambda k:S[k]==(1<<F[k])-1
mk=lambda ks:'('+''.join(sorted(ks))+')'
# Theorem J2: two branches or more: X1 = root with everything but C2, C2; X2 = root with everything but C1, C1
c=Counter();byn=defaultdict(Counter)
for k in list(S):
    ks=kids(k);n=size(k)
    if len(ks)<2: continue
    x=byn[n];x['root with 2+ branches']+=1;x['full']+=full(k);J=0;hit=False;hitJ=False
    for i in range(len(ks)):
        C=ks[i];X=mk(ks[:i]+ks[i+1:]);nc=size(C)-F[C];f=F[X];d=S[X]&S[C]
        for t in range(14):
            if d>>t&1: J|=1<<f-1-t|1<<nc+t
        if full(X) and full(C) and nc<=f<=F[C]: hitJ=True
    x['set given by joining at the root']+=J==S[k];x['full given']+=J==S[k] and full(k)
    assert J&~S[k]==0
    if len(ks)==2:
        for C1,C2 in (ks,ks[::-1]):
            X1,X2=mk([C1]),mk([C2]);n1,n2=size(C1)-F[C1],size(C2)-F[C2]
            if n1>=n2 and all(map(full,(C1,C2,X1,X2))) and (1+n1<=F[C2] or 1+n2<=F[C1] and n1<=size(C2)): hit=True
        if hit: assert full(k),k
        x['two branches']+=1;x['two branches, full']+=full(k);x['J2 applies']+=hit;x['J applies']+=hitJ
for n in range(8,14): print(n,dict(byn[n]))
# marked joining rule: O = slots of the root with y clean and not between root and gap; from pairs table built by brute force on names is heavy, so use the lines of marks through check.py
