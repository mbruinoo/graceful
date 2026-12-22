#!/usr/bin/env python3
"""mine.py OUTFILES : ROOTS=all results; for candidate classes of rooted trees, how many members and how many without a build (with the first one)."""
import sys, collections
C=collections.OrderedDict()
def feats(n,adj,v):
    par={v:-1}; order=[v]
    for a in order:
        for b in adj[a]:
            if b!=par[a]: par[b]=a; order.append(b)
    dep={v:0}
    for a in order[1:]: dep[a]=dep[par[a]]+1
    k={a:len(adj[a])-(a!=v) for a in order}; inn=[a for a in order if k[a] and a!=v]
    lf={a:sum(k[b]==0 for b in adj[a] if b!=par[a]) for a in order}; h=max(dep.values()); D=k[v]
    odd=all(k[a]%2 for a in inn); even=all(k[a]%2==0 for a in inn); same=len({dep[a] for a in order if k[a]==0})==1
    O=sum(k[a]%2 for a in adj[v]); top=D==max(map(len,adj))
    yield 'nonroot internal odd',odd
    yield 'nonroot internal odd, root odd',odd and D%2
    yield 'nonroot internal odd, root odd, leaves one depth',odd and D%2 and same
    yield 'nonroot internal odd, root even',odd and D%2==0
    yield 'nonroot internal odd, root has a leaf',odd and lf[v]>0
    yield 'nonroot internal even',even
    yield 'nonroot internal even, leaf on each internal',even and all(lf[a] for a in inn)
    yield '2+ leaves on every internal',all(lf[a]>1 for a in inn+[v])
    yield '1+ leaves on every internal',all(lf[a]>0 for a in inn+[v])
    yield '1+ leaves on every internal, v largest',top and all(lf[a]>0 for a in inn+[v])
    yield '2+ leaves on every internal, v largest',top and all(lf[a]>1 for a in inn+[v])
    yield 'depth 2',h==2
    yield 'depth 2, not (even number of odd kids and no even kid)',h==2 and not(O%2==0 and O==D)
    yield 'depth 2, O odd or 0',h==2 and (O%2 or O==0)
    yield 'depth 2, v largest',h==2 and top
    yield 'depth 3, v largest',h==3 and top
    yield 'depth 3, deg v>=3',h==3 and D>2
    yield 'v leaves >= half of nodes',2*lf[v]>=n
    yield 'v leaves >= third of nodes',3*lf[v]>=n
    yield 'deg v >=3',D>2
    yield 'deg v >=4',D>3
    yield 'deg v >= n/2',2*D>=n
    yield 'deg v >= n/3',3*D>=n
for f in sys.argv[1:]:
    for l in open(f):
        h,r=l.rstrip().split('|'); e=h.split()[2:]; n=int(h.split()[1]); adj=[[] for _ in range(n)]
        for x in e: a,b=map(int,x.split('-')); adj[a].append(b); adj[b].append(a)
        for z in r.split():
            v,s=z.split(':')
            for k,t in feats(n,adj,int(v)):
                if k not in C: C[k]=[0,0,None]
                if t:
                    C[k][0]+=1
                    if s[0]!='1': C[k][1]+=1; C[k][2]=C[k][2] or '%d: %s root %s'%(n,' '.join(e),v)
for k,(a,b,c) in C.items(): print('%-60s %7d  without %6d  %s'%(k,a,b,c or ''))
