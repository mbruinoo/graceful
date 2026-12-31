"""S2. General position, checked symbolically mod 3 (own program, from the text of WEAVE_SHORT section 4).
Every mark is a linear form in the positions (constants and carries left out): edge at x: x; edge at y in row 2: y;
base edge with sum b: MINUS b, because at a marked digit x+y-1 = 2x = -x (mod 3).  Two marks can be told apart for large t
iff the difference of the forms is not 0 and not in the span of (E),(E1),(E2) mod 3.  Same for the row-0 numbers of 'Pieces'
(differences and sums).  Also: the counts of the moves come out even.   usage: forms.py cases seed maxdeg"""
import random,sys,itertools
from collections import Counter
def F_(*ts):
    c=Counter()
    for s,v in ts: c[v]+=s
    return {v:a%3 for v,a in c.items() if a%3}
def lin(cs):
    c=Counter()
    for a,f in cs:
        for v,b in f.items(): c[v]+=a*b
    return {v:x%3 for v,x in c.items() if x%3}
def forest(R,mx):
    while 1:
        m=R.randint(1,5);outs=[1]*m
        for i in range(1,m): outs[R.randrange(i)]+=1
        nodes=[];adj={};ext={};side={}
        for c,o in enumerate(outs):
            n=R.choice([1,1,1,2,3,4,5,8]);fl=R.randrange(2)
            for i in range(n):
                v=(c,i);nodes.append(v);adj[v]=[];ext[v]=0
                if i: p=(c,R.randrange(i));adj[v].append(p);adj[p].append(v);side[v]=1-side[p]
                else: side[v]=fl
            hub=(c,R.randrange(n));con=R.random()<.4
            for _ in range(o): ext[hub if con else (c,R.randrange(n))]+=1
        deg={v:len(adj[v])+ext[v] for v in nodes}
        if 2<max(deg.values())<=mx: return nodes,adj,ext,side,deg
def star(d,s): # one branch node, d-1 leaf clusters
    nodes=[(i,0) for i in range(d)];return nodes,{v:[] for v in nodes},{v:(d if v==(0,0) else 1) for v in nodes},{v:(s if v[0] else 0) for v in nodes},{v:(d if v==(0,0) else 1) for v in nodes}
def one(d,s,k): # one cluster: branch node, k leaves in it, rest outside as leaf clusters
    nodes=[(0,i) for i in range(k+1)]+[(i,0) for i in range(1,d-k)]
    c=(0,0);adj={v:([c] if v[0]==0 else []) for v in nodes};adj[c]=[(0,i) for i in range(1,k+1)]
    ext={v:0 if v[0]==0 else 1 for v in nodes};ext[c]=d-k
    side={v:(1 if v[0]==0 else s) for v in nodes};side[c]=0
    return nodes,adj,ext,side,{v:len(adj[v])+ext[v] for v in nodes}
bad=Counter();stat=Counter()
def test(F,s0):
    nodes,adj,ext,side,deg=F;assert sum(deg[v]-2 for v in nodes)==-1
    X=[v for v in nodes if side[v]==s0];Y=[v for v in nodes if side[v]!=s0];be=sum(deg[v]-2 for v in X)+1
    if not X or be<0: return
    stat['cases']+=1;dD={v:len(adj[v]) for v in nodes}
    nT=be+len(X)+5;nU=len(X)+nT-1;m2=len(Y)+be+sum(ext.values())+5;n2=m2+sum(dD[v]-1 for v in Y)
    T1=[('T1',i) for i in range(nT)];U1=[('U1',i) for i in range(nU)];T2=[('T2',i) for i in range(n2)];U2=[('U2',i) for i in range(m2)]
    E=F_(*[(deg[v]-2,v) for v in nodes])
    E1=F_(*[(1,v) for v in X+T1],*[(-1,v) for v in U1])
    E2=F_(*[(deg[v]-1,v) for v in X],*[(1,v) for v in T1+U2],*[(-1,v) for v in U1+T2],*[(dD[v]-1,v) for v in Y])
    span=[lin([(a,E),(b,E1),(c,E2)]) for a in range(3) for b in range(3) for c in range(3)]
    small=[s for s in span if len(s)<=6];stat['least size of E: %d'%len(E)]+=1
    def ok(f,where):
        stat['forms']+=1
        if not f or f in small: bad[where]+=1;return bad.total()<6 and print('BAD',where,f,F)
    def stage(marks,sums,name):
        A=[('edge',F_((1,v))) for v in marks]+[('sum',F_(*[(-1,v) for v in b])) for b in sums]
        for _,f in A: ok(f,name+' alone')
        for (s,f),(t,g) in itertools.combinations(A,2): ok(lin([(1,f),(-1,g)]),name+' '+s+'-'+t)
    # stage 2
    fT=T1[be:];fU=U1[:];ed=[];su=[(t,) for t in T1[:be]]+[(v,u) for v in Y for u in adj[v]]
    for v in X:
        if ext[v]==0: ed.append(v);su.append((fT.pop(),v))
        for _ in range(ext[v]-1): u=fU.pop();ed.append(u);su.append((v,u))
    while fT: u=fU.pop();ed.append(u);su.append((fT.pop(),u))
    de=sum(dD[v] for v in Y);assert len(fU)==de;gU=U2[:];gT=T2[:];ups=list(U2)
    for v in Y: ed.append(v);su.append((gU.pop(),v));ups.append(v)
    while gU: t=gT.pop();ed.append(t);su.append((gU.pop(),t));ups.append(t)
    assert len(gT)==de
    for u,t in zip(fU,gT): ed+=[u,t];su.append((u,t))
    stage(ed+U2,su,'stage2')                      # base edges at U2 are protected
    # stage 1
    fU=U1[:];fT=T1[:];t=fT.pop();ed=[t];su=[(t,)];y0=list(U1)
    for v in X+fT: ed.append(v);su.append((fU.pop(),v));y0.append(v)
    assert not fU;stage(ed+U1+ups,su,'stage1')
    # row 0 numbers that are joined
    for a,b in itertools.combinations(y0+ups,2): ok(F_((1,a),(-1,b)),'arc =');ok(F_((1,a),(1,b)),'arc w-2')
    # upper neighbours of U2 not in X,T1,U1
    for a in ups:
        for b in X+T1+U1: ok(F_((1,a),(-1,b)),'upper nb')
    # stage 3
    gU=U2[:];gT=T2[:];ed=[];su=[]
    for i in range(be): p=gU.pop();ed.append(p);su.append((p,))
    for v in Y:
        if ext[v]==0: ed.append(v);su.append((gT.pop(),v))
        for _ in range(ext[v]-1): p=gU.pop();ed.append(p);su.append((v,p))
    while gT: p=gU.pop();ed.append(p);su.append((gT.pop(),p))
    assert not gU;stage(ed,su,'stage3')
n,seed,mx=map(int,sys.argv[1:]);R=random.Random(seed)
for d in range(3,12):
    for s in (0,1):
        for z in (0,1): test(star(d,s),z)
        for k in range(1,d):
            for z in (0,1): test(one(d,s,k),z)
for _ in range(n):
    F=forest(R,mx)
    for z in (0,1): test(F,z)
print(dict(stat));print('bad:',dict(bad))
# order of steps in Lemma 10': open1 S open2 close1 S open3 close2 ... S close_n ; every proper run must hold half a pair or be one step
for n in range(1,40):
    q=[('o',1)]
    for i in range(1,n+1): q+=[('S',i)]+([('o',i+1),('c',i)] if i<n else [('c',n)])
    L=len(q)
    for i in range(L):
        for j in range(i+1,L+1):
            if (i,j)==(0,L) or j==i+1: continue
            r=q[i:j];assert any((('o',k) in r)!=(('c',k) in r) for k in range(1,n+1)),(n,i,j)
print('order with overlapping pairs: right for 1..39 steps')
