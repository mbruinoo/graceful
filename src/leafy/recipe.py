#!/usr/bin/env python3
"""recipe.py : the recipes of WRITEUP.md, run with no search, every build re-checked.
  recipe.py many  k count seed     random tree S on k nodes, every node gets a random number of leaves in 6k..6k+9, random start   (Theorem 1)
  recipe.py sharp k count seed     same, leaf numbers at the node-by-node bound 3D+m+8 of the proof, plus 0 or 1
  recipe.py few   k count seed     leaf numbers chosen by the recipe, between 1 and k                                             (Theorem 2)
  recipe.py comb  A J              comb, arms of A (odd) spine nodes round the middle, J (odd, at least 11) leaves on every spine node (Prop. 4)
  recipe.py alt   A V              same arms, 1,3,1,3,..,1 leaves outward, V on the middle                                         (Prop. 4)
Shapes of S: uniform attachment, thin, bushy, broom, spider, path, in turn."""
import sys,random
class Machine:
    def __init__(s,v): s.S=[[v],[]];s.f=[0,-1];s.E=[];s.walk=[]
    def step(s,side,up,node,parent):
        o=1-side;i=s.f[side]
        assert 0<=i<len(s.S[side]) and s.S[side][i]==parent,'finger is not on the parent'
        s.S[o if up else side].append(node);s.f[o]+=1 if up else -1;s.E.append((parent,node));s.walk.append((side,up,parent))
def check(M,edges,stages=False):
    """tree right, labels 0..m once each, brackets 1..m once each; optionally every stage with the hole closed up"""
    m=len(edges);assert {frozenset(e) for e in M.E}=={frozenset(e) for e in edges} and len(M.E)==m
    lab={x:i for i,x in enumerate(M.S[0])};lab.update({x:m-i for i,x in enumerate(M.S[1])})
    assert sorted(lab.values())==list(range(m+1)) and sorted(abs(lab[a]-lab[b]) for a,b in M.E)==list(range(1,m+1))
    if stages:
        for t in range(1,m):
            on={x for e in M.E[:t] for x in e};r=m-t;p=sum(1 for x in M.S[0] if x in on)
            assert sorted(abs((lab[a]-r*(lab[a]>=p))-(lab[b]-r*(lab[b]>=p))) for a,b in M.E[:t])==list(range(1,t+1))
    return m+1
def order(g,v):
    T=[v];par=[-1];i=0
    while i<len(T):
        for y in g[T[i]]:
            if par[i]<0 or y!=T[par[i]]: T.append(y);par.append(i)
        i+=1
    return T,par
def first_walk(g,v,c,fresh):
    """Turns 0..k-2. c: wanted numbers of children (only the parity is used), or None: numbers are chosen. Returns machine, delta, d, used"""
    T,par=order(g,v);k=len(T);ch=[[] for _ in T]
    for l in range(1,k): ch[par[l]].append(l)
    M=Machine(v);pos={-1:-1,0:0};dl=[];dd=[];used=[]
    for i in range(k-1):
        s=i%2;own=[l for l in ch[i] if l%2==s];opp=[l for l in ch[i] if l%2!=s];m=len(ch[i])
        D=len(M.S[s])-1-pos[i]; assert D==len(M.S[1-s])-1-pos[i-1]
        def places(ls,start,room):           # lowest places with the right parity (or simply the lowest)
            at=start
            for l in ls:
                if c is not None and (at-pos[l-2]-c[T[l-1]])%2: at+=1
                pos[l]=at;at+=1
            assert at-start<=room or room<0
        places(opp,len(M.S[1-s]),-1)
        delta=pos[i+1]-pos[i-1]
        if c is None: d=len(own)+(1 if delta==1 and len(opp)==len(own)+1 else 0)
        else: d=m+1 if m else 0
        places(own,len(M.S[s]),d); u=delta+d
        inv={pos[l]:l for l in ch[i] if l%2!=s};at=len(M.S[1-s]);assert all(p<at+u for p in inv)
        for q in range(at,at+u): M.step(s,True,T[inv[q]] if q in inv else fresh(T[i]),T[i])
        inv={pos[l]:l for l in own};at=len(M.S[s]);assert all(p<at+d for p in inv)
        for q in range(at,at+d): M.step(s,False,T[inv[q]] if q in inv else fresh(T[i]),T[i])
        assert M.S[1-s][M.f[1-s]]==T[i+1]; dl.append(delta);dd.append(d);used.append(u+d)
    return M,T,ch,dl,dd,used
def retrace(M,extra,fresh):
    """Lemma 3: walk back, then forward again, hanging leaves only; extra[x] = number of leaves still wanted on x beyond the two walks (even)"""
    W=list(M.walk)
    for s,up,x in reversed(W): M.step(s,not up,fresh(x),x)
    for s,up,x in W:
        while extra.get(x,0)>0: M.step(s,True,fresh(x),x);M.step(s,False,fresh(x),x);extra[x]-=2
        M.step(s,up,fresh(x),x)
def newleaf():
    n=[0]
    def f(x): n[0]+=1;return ('leaf',x,n[0])
    return f
def shape(k,t,r):
    if t==0: E=[(r.randrange(v),v) for v in range(1,k)]
    elif t==1: E=[(r.randrange(v) if r.random()<4/k else v-1,v) for v in range(1,k)]
    elif t==2: E=[(r.randrange(max(1,int(v**.5))),v) for v in range(1,k)]
    elif t==3: E=[(v-1 if v<=k//2 else 0,v) for v in range(1,k)]
    elif t==4:
        w=r.randint(3,6);E=[(max(0,v-w),v) for v in range(1,k)]
    else: E=[(v-1,v) for v in range(1,k)]
    g={v:[] for v in range(k)}
    for a,b in E:g[a].append(b);g[b].append(a)
    for v in g:r.shuffle(g[v])
    return g
def theorem1(g,v,J):
    c={x:J[x]+len(g[x])-(x!=v) for x in g};f=newleaf();M,T,ch,dl,dd,used=first_walk(g,v,c,f);k=len(T)
    for i in range(k-1): assert (c[T[i]]-dl[i])%2==0 and c[T[i]]>=3*dl[i]+2*dd[i],'too few leaves'
    for i in range(k-2,-1,-1):
        for _ in range(dl[i]): M.step(i%2,False,f(T[i]),T[i])
    for i in range(k-1):
        for _ in range((c[T[i]]-3*dl[i]-2*dd[i])//2): M.step(i%2,True,f(T[i]),T[i]);M.step(i%2,False,f(T[i]),T[i])
        for _ in range(dl[i]): M.step(i%2,True,f(T[i]),T[i])
    for _ in range(c[T[-1]]): M.step((k-1)%2,True,f(T[-1]),T[-1])
    return M
def tree(g,M,J=None):
    """edges of the target tree, leaves named as the machine named them, counts compared with J"""
    E=[(a,b) for a in g for b in g[a] if a<b];cnt={}
    for x in M.S[0]+M.S[1]:
        if isinstance(x,tuple):E.append((x[1],x));cnt[x[1]]=cnt.get(x[1],0)+1
    if J: assert all(cnt.get(x,0)==J[x] for x in g),'wrong leaf numbers'
    return E,cnt
def alt(A,V):
    """arms x1..xA, y1..yA round 0; leaves 1,3,1,..,1 outward (A odd, A >= 5). The walk of Proposition 4."""
    f=newleaf();x=lambda i:i;y=lambda i:A+i;lf=0;L,H=0,1
    g={v:[] for v in range(2*A+1)}
    for a in (x,y):
        p=0
        for i in range(1,A+1):g[p].append(a(i));g[a(i)].append(p);p=a(i)
    M=Machine(0)
    def go(side,node,*moves):                          # node -> other stack, -node -> own stack; '=' own leaf, 0 other leaf
        for mv in moves: M.step(side,mv!='=',f(node) if mv in (0,'=') else mv,node)
    go(L,0,*([lf]*V),x(1),y(1)); go(H,y(1),lf,y(2)); go(L,y(2),'='); go(H,x(1),'=',x(2)); go(L,y(2),y(3),lf,lf)
    for i in range(3,A+1,2):
        go(H,y(i),*([lf,y(i+1)] if i<A else [lf]))
        go(L,x(i-1),lf,x(i),lf,lf)
        if i<A: go(H,x(i),*([lf,x(i+1)] if i<A-2 else [x(i+1),lf])); go(L,y(i+1),lf,y(i+2),lf,lf)
        else: go(H,x(i),lf)
    return M,g,f
if __name__=='__main__':
    mode=sys.argv[1];A=list(map(int,sys.argv[2:]))
    if mode in('comb','alt'):
        a,q=A;M,g,f=alt(a,q if mode=='alt' else 1)
        if mode=='comb':
            c1={z:sum(1 for w in M.walk if w[2]==z) for z in g}
            ex={z:q+len(g[z])-(z!=0)-3*c1[z] for z in g};assert all(e>=0 and e%2==0 for e in ex.values()),ex
            retrace(M,ex,f)
        E,cnt=tree(g,M,{z:q for z in g} if mode=='comb' else None);print(mode,A,'built and checked,',check(M,E,len(E)<700),'nodes; leaves on the spine',sorted(set(cnt.values())))
    if mode in('many','sharp','few'):
        k,cnt,seed=A;r=random.Random(seed);big=0;ratio=0
        for q in range(cnt):
            g=shape(k,q%6,r);v=r.randrange(k)
            if mode=='few':
                f=newleaf();M,T,ch,dl,dd,used=first_walk(g,v,None,f);M.step((k-1)%2,True,f(T[-1]),T[-1])
                E,c=tree(g,M);assert all(1<=c[x]<=k for x in g);ratio=max(ratio,max(c.values())/k)
            else:
                J={x:r.randint(6*k,6*k+9) for x in g}
                if mode=='sharp':
                    T,par=order(g,v);D=0
                    for i,x in enumerate(T):
                        m=len(g[x])-(x!=v);J[x]=3*D+m+8+r.randint(0,1);D+=m+1 if m else 0
                M=theorem1(g,v,J);E,_=tree(g,M,J)
            big=max(big,check(M,E,len(E)<150))
        print(mode,'k',k,'trees',cnt,'all built and checked; largest',big,'nodes' + ('; most leaves on a node / k = %.2f'%ratio if mode=='few' else ''))
