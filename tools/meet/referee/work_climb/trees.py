# referee A: trees on 4..16 nodes, the five, section 7. usage: python3 -I trees.py <dir with srch>
import sys, itertools, subprocess
from math import ceil
SC=sys.argv[1]
def adj_of(par):
    a=[[] for _ in range(len(par)+1)]
    for i,p in enumerate(par,1): a[i].append(p); a[p].append(i)
    return a
def rooted(a,v,p): return '('+''.join(sorted(rooted(a,u,v) for u in a[v] if u!=p))+')'
def canon(a):
    n=len(a); deg=[len(x) for x in a]; layer=[i for i in range(n) if deg[i]<=1]; rem=n
    while rem>2:
        rem-=len(layer); nx=[]
        for v in layer:
            for u in a[v]:
                deg[u]-=1
                if deg[u]==1: nx.append(u)
        layer=nx
    return min(rooted(a,v,-1) for v in layer)
def alltrees(N):
    out={1:[[]]}
    for n in range(2,N+1):
        seen={}
        for par in out[n-1]:
            for v in range(n-1):
                q=par+[v]; c=canon(adj_of(q))
                if c not in seen: seen[c]=q
        out[n]=list(seen.values())
    return out
def par_from(spec):  # node = list of children
    par=[]
    def go(node,me):
        for ch in node:
            par.append(me); go(ch,len(par))
    go(spec,0); return par
L=[]; Y=[[L],[L],[L]]
FIVE_PAR=[par_from(t) for t in ([[[L]]], [L,L,L], Y, Y+[L], [[L],[L],[L,L]])]
FIVE={canon(adj_of(p)) for p in FIVE_PAR}; assert len(FIVE)==5
def run(lines):
    r=subprocess.run([SC+'/srch'],input='\n'.join(lines)+'\n',capture_output=True,text=True,check=True).stdout
    return [list(map(int,l.split())) for l in r.split('\n') if l]
def cols(par):
    col=[0]
    for p in par: col.append(col[p]^1)
    return col
def verify(par,f,need):
    n=len(par)+1; assert sorted(f)==list(range(n))
    col=cols(par); lo=[f[i] for i in range(n) if col[i]==0]; hi=[f[i] for i in range(n) if col[i]==1]
    assert max(lo)<min(hi) or max(hi)<min(lo)
    s=len({abs(f[i]-f[p]) for i,p in enumerate(par,1)}); assert s>=need,(s,need,par); return s
def bipbest(par):
    n=len(par)+1; col=cols(par)
    A=[i for i in range(n) if col[i]==0]; B=[i for i in range(n) if col[i]==1]; a=len(A); best=0; f=[0]*n
    ed=list(enumerate(par,1))
    for x in itertools.permutations(range(a)):
        for v,l in zip(A,x): f[v]=l
        for y in itertools.permutations(range(a,n)):
            for v,l in zip(B,y): f[v]=l
            s=len({abs(f[i]-f[p]) for i,p in ed})
            if s>best: best=s
    return best
T=alltrees(16); keep=[]; lines=[]
for n in range(4,17):
    for par in T[n]:
        if canon(adj_of(par)) in FIVE: print('five: n',n,'bipartite best',bipbest(par),'target',ceil(10*n/13)); continue
        keep.append(par); lines.append(f"{len(keep)-1} {n} {ceil(10*n/13)} "+' '.join(map(str,par)))
print('counts',[len(T[n]) for n in range(4,17)])
res=run(lines); bad=[r for r in res if not r[1]]
for r in res:
    if r[1]: verify(keep[r[0]],r[3:],ceil(10*(len(keep[r[0]])+1)/13))
print('non-five trees 4..16:',len(keep),'found',len(res)-len(bad),'bad',bad[:5])
print('control Y target 6:',run(["0 7 6 "+' '.join(map(str,FIVE_PAR[2]))])[0][1:3])
# section 7
for q in range(1,1000,2):
    a=2*q+1; z=a-1; S=set(); used=[0]; ys=[]
    for i in range(q):
        y=(q-1)//2+i if i<=(q-1)//2 else i-(q+1)//2; ys.append(y)
        S.add(y+1)
        for x in (i+1,q+i+1): used.append(x); S.add(x+y+1)
    assert sorted(used)==list(range(a)) and sorted(ys)==list(range(q)) and S==set(range(1,(5*q+1)//2+1))
print('section 7 rule ok for odd q<1000')
print('9-node trees with bipartite best 7 or less:',[b for b in (bipbest(p) for p in T[9]) if b<=7])
