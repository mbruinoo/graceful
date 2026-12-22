"""Two (or more) branches at once, read from enum two: v, t empty slots, M new slots."""
from lib import *
from itertools import combinations_with_replacement as cw
def rd(f): return {int(a):(int(b),int(c)) for a,b,c in (l.split() for l in open(S+f))}
bits=lambda m:[t for t in range(40) if m>>t&1]
P={1:T(())}
for i in range(2,21): P[i]=T((P[i-1],))
F=lambda bs:mix((7+sum(mix(b.h) for b in bs))&U)
print('single legs with a throat (t):',{a:bits(rd('one_%d.txt'%a).get(F([P[a]]),(0,0))[1]) for a in range(2,13)})
exc=[];one=[];n=0;deeper=[]
al={1:0}
for a in range(2,13): al[a]=max(bits(rd('one_%d.txt'%a)[F([P[a]])][1]),default=-1)
for M in range(4,13):
    D=rd('legs_%d.txt'%M)
    for k in (2,3,4):
        for ls in cw(range(1,M),k):
            if sum(ls)!=M: continue
            x,y=D.get(F([P[a] for a in ls]),(0,0));miss=[t for t in range(M-k+1) if not x>>t&1];over=[t for t in bits(x) if t>M-k];assert not over
            if min(ls)>1:
                n+=1
                if miss: exc.append((ls,miss))
                if k==2 and max(bits(y),default=-1)>al[max(ls)]: deeper.append((ls,bits(y),al[max(ls)]))
            elif miss: one.append((ls,miss))
print('sets of 2 to 4 legs of >=2 nodes, M<=12:',n,'exceptions (legs, missing t):',exc);print('two legs with throat reaching deeper than the longer leg alone:',deeper)
print('with a leg of ONE node allowed, exceptions:',len(one),one[:12])
R=rooted(11)
for M in range(2,13):
    D=rd('two_%d.txt'%M);c=g=0;miss=[]
    for a in range(1,M//2+1):
        for i,A in enumerate(R[a]):
            for j,B in enumerate(R[M-a]):
                if 2*a==M and j<i: continue
                x=D.get(F([A,B]),(0,0))[0];c+=1;f=x==(1<<(M-1))-1;g+=f
                if not f: miss.append((A.s,B.s,[t for t in range(M-1) if not x>>t&1],x==0,max(A.s.count('()'),0)))
    nz=[m[:2] for m in miss if m[3]]
    def crowd(s):                              # most leaves on one node
        b=0;st=[]
        for i,ch in enumerate(s):
            if ch=='(': st.append(0)
            else:
                st.pop()
                if s[i-1]=='(' and st: st[-1]+=1;b=max(b,st[-1])
        return b
    small=[m[:3] for m in miss if crowd(m[0])<3 and crowd(m[1])<3]
    print('M',M,'pairs',c,'every t to M-2:',g,'miss some t:',c-g,'| no t at all:',nz[:4],len(nz),'| missing with at most 2 leaves on a node:',len(small),small[:3])
