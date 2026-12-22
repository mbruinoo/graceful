# hang a bare path of r nodes on every node q of T': smallest I_p(new)/I_p(old).  python3 hang.py n r
import sys; from collections import defaultdict; from mono import parse,enc,nodes
n,r=int(sys.argv[1]),int(sys.argv[2]); I={}
for m in (n,n+r):
    for l in open('out/r%d'%m):
        t=l.split()
        if int(t[7])>0 and int(t[2])>=3: I[t[6]]=int(t[13])
path=[False,[]]
for _ in range(r-1): path=[False,[path]]
S=defaultdict(list)
for s,i in I.items():
    if len(s)!=2*n: continue
    x=parse(s); L=list(nodes(x)); dv=len(x[1]); md=max(dv,max(len(q[1])+1 for q,_,d in L if d))
    seen=set()
    for q,par,d in L:
        q[1].append(path); t=enc(x); q[1].pop()
        if t in seen: continue
        seen.add(t); j=I.get(t,0); e=((j/i if i else 9e9),i,j,s,t)
        if dv>=4: S['deg v>=4'].append(e)
        if dv==3 and md==3: S['deg v=3, largest'].append(e)
for k in S:
    e=sorted(S[k]); print(n,'path',r,k,'cases',len(e),'drops',sum(a[0]<1 for a in e),'median ratio %.0f'%e[len(e)//2][0],'least:',' '.join('%d>%d %s'%(a[1],a[2],a[4]) for a in e[:3]))
