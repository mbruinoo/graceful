"""Search for the example of tip_example.py: python3 tip_example_find.py SEED. Every piece is labelled by trying all; the root place must rise from I to IV."""
import random, sys, itertools, json
from functools import lru_cache
LET={0:0,1:1,2:2,3:3}
def build(word,Gedges,gn,gj):
    # returns adjacency, spine ids per letter, nodes per letter, G nodes
    n=0;E=[];sp=[];grp=[]
    for i,c in enumerate(word):
        s=n;n+=1;sp.append(s);g=[s]
        if i:E.append((sp[i-1],s))
        if c==1:E.append((s,n));g.append(n);n+=1
        if c==2:E+= [(s,n),(n,n+1)];g+=[n,n+1];n+=2
        grp.append(g)
    G=list(range(n,n+gn));E+=[(a+n,b+n) for a,b in Gedges];E.append((sp[-1],n+gj))
    return n+gn,E,sp,grp,G
def labs(nodes,edges,col,ends):
    """all sum labellings of a piece: dict (places of ends)->labelling"""
    nodes=list(nodes);S=set(nodes);ed=[e for e in edges if e[0] in S and e[1] in S]
    A=[v for v in nodes if col[v]==0];B=[v for v in nodes if col[v]==1]
    adj={v:[] for v in nodes}
    for a,b in ed:adj[a].append(b);adj[b].append(a)
    order=[nodes[0]];seen={nodes[0]}
    for v in order:
        for u in adj[v]:
            if u not in seen:seen.add(u);order.append(u)
    par={}
    for i,v in enumerate(order):
        for u in adj[v]:
            if u in order[:i]:par[v]=u
    size=[len(A),len(B)];out={};pl={};used=[set(),set()];sums=set()
    def rec(i):
        if i==len(order):
            k=tuple(pl[e] for e in ends)
            out.setdefault(k,dict(pl));return
        v=order[i];c=col[v]
        for p in range(size[c]):
            if p in used[c]:continue
            if v in par:
                s=p+pl[par[v]]
                if s in sums:continue
                sums.add(s)
            used[c].add(p);pl[v]=p
            rec(i+1)
            used[c].discard(p);del pl[v]
            if v in par:sums.discard(s)
    rec(0);return out
def solve(word,G,arr,above=-1):
    n,E,sp,grp,GN=G
    adj={v:[] for v in range(n)}
    for a,b in E:adj[a].append(b);adj[b].append(a)
    col={0:0};st=[0]
    while st:
        v=st.pop()
        for u in adj[v]:
            if u not in col:col[u]=1-col[v];st.append(u)
    gj=[b if a==sp[-1] else a for a,b in E if (a==sp[-1] and b in GN) or (b==sp[-1] and a in GN)][0]
    L=len(word);cache={}
    order=arr
    np=3 if 'p2' in order else 2
    for cuts in itertools.combinations(range(1,L),np-1):
        b=[0,*cuts,L]
        P={f'p{i}':(sum((grp[j] for j in range(b[i],b[i+1])),[]),sp[b[i]],sp[b[i+1]-1]) for i in range(np)}
        P['G']=(GN,gj,gj)
        sz={k:len(v[0]) for k,v in P.items()}
        if any(sz[k]<3 or sz[k]>10 for k in sz):continue
        if not cond[tuple(order)](sz):continue
        st0=[0,0];start={};bs=[]
        for k in order:
            start[k]=tuple(st0)
            for v in P[k][0]:st0[col[v]]+=1
            bs.append(st0[0]+st0[1]-1)
        bs=set(bs[:-1])
        T={}
        for k in order:
            key=tuple(P[k][0])
            if key not in cache:cache[key]=labs(P[k][0],E,col,(P[k][1],P[k][2]))
            T[k]=cache[key]
        root=P['p0'][1];rc=col[root];c0=sum(1 for v in P['p0'][0] if col[v]==rc)
        chain=[f'p{i}' for i in range(np)]+['G']
        if c0-1+start['p0'][rc]<=above:continue
        def rec(i,last,bl,ch):
            if i==len(chain):return ch if not bl else None
            k=chain[i]
            for (f,l),lab in T[k].items():
                if i==0 and f!=c0-1:continue
                F=f+start[k][col[P[k][1]]];La=l+start[k][col[P[k][2]]]
                nb=bl
                if i:
                    s=last+F
                    if s not in bl:continue
                    nb=bl-{s}
                r=rec(i+1,La,nb,ch+[(k,lab)])
                if r:return r
        r=rec(0,None,frozenset(bs),[])
        if r:
            place={}
            for k,lab in r:
                for v,p in lab.items():place[v]=p+start[k][col[v]]
            blk={v:k for k in P for v in P[k][0]}
            na=sum(1 for v in range(n) if col[v]==0)
            f={v:(place[v] if col[v]==0 else n-1-place[v]) for v in range(n)}
            assert sorted(f.values())==list(range(n)) and sorted(abs(f[a]-f[b]) for a,b in E)==list(range(1,n))
            return dict(rootplace=c0-1+start['p0'][rc],order=order,blk=blk,f=f,col=col,sizes=sz)
A1=('p0','p1','G');A2=('p0','p1','p2','G');A3=('G','p2','p0','p1');A4=('p2','G','p0','p1')
cond={A1:lambda s:s['p0']<s['p1'],A2:lambda s:s['p1']<=s['p0'] and s['p1']<=s['p2'],A3:lambda s:s['p0']<=s['p1'] and s['p0']<=s['p2'],A4:lambda s:s['p1']<=s['p0']}
Gs=[([(0,1),(1,2),(1,3),(1,4)],5,0),([(0,1),(1,2),(1,3)],4,0),([(0,1),(1,2),(2,3),(1,4)],5,1),([(0,1),(0,2),(0,3),(0,4)],5,0)]
random.seed(int(sys.argv[1]));best=0
import time;t=time.time()
while time.time()-t<100:
    w=[random.choice([0,1,1]) for _ in range(random.randint(7,9))]
    if not any(w):continue
    g=Gs[random.randrange(4)]
    G=build(w,*g)
    if not 17<=G[0]<=23:continue
    R=[];ab=-1
    for a in (A1,A2,A3,A4):
        r=solve(w,G,a,ab)
        if not r:break
        R.append(r);ab=r['rootplace']
    if len(R)>best:best=len(R);print(best,w,g,G[0],round(time.time()-t),flush=True)
    if len(R)==4:
        json.dump(dict(word=w,G=g,n=G[0],E=G[1],sp=G[2],grp=G[3],GN=G[4],R=R),open('/tmp/claude-0/s/602945772394/scratchpad/ex/new%s.json'%sys.argv[1],'w'));print([r['sizes'] for r in R]);break
