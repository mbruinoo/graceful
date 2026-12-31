# Referee's own check of CORNER.md section 3 (a),(b); also edges from the far component to the boundary of B (section 4.1).
import random, math
from collections import deque
def add(G,a,b): G.setdefault(a,[]).append(b); G.setdefault(b,[]).append(a)
def comb(n,T2,bare=0,branch=1):
    G={}; P=[0]; k=1
    while len(P)<T2:
        for _ in range(bare if len(P)%5==0 else 0): add(G,P[-1],k); P.append(k); k+=1
        add(G,P[-1],k); P.append(k); k+=1
    P=P[:len(P)//2*2]
    hang=[v for i,v in enumerate(P) if i%(bare+1)==0] if bare else P
    hi=0
    for v in hang:
        add(G,v,k); k+=1
    roots=[x for x in range(k) if x not in set(P)]
    while k<n:                                   # grow far trees with bounded degree below the teeth
        v=random.choice(roots)
        if len(G[v])<3:
            add(G,v,k); roots.append(k); k+=1
    return G,P
def core(n,T2):                    # path, then one balanced binary tree of bounded degree hanging at its end, depth about log n
    G={};k=1;P=[0]
    for i in range(1,T2): add(G,P[-1],k);P.append(k);k+=1
    for v in P: add(G,v,k);k+=1
    q=deque([k-1])
    while k<n:
        v=q.popleft()
        for _ in (0,1): add(G,v,k);q.append(k);k+=1
    return G,P
def ball(G,S,r):
    seen=set(S);fr=list(S)
    for _ in range(r):
        fr=[y for x in fr for y in G[x] if y not in seen and not seen.add(y)]
    return seen
def run(G,P,s0,seed):
    R=random.Random(seed);N=len(G)-1;T=len(P)//2;lab={};U=set();places=set()
    real=lambda e,u:T+u if e==0 else N-T-u
    def put(v,e,u): assert v not in lab and (e,u) not in U; lab[v]=real(e,u);U.add((e,u))
    for i,v in enumerate(P): put(v,i%2,i//2-T)
    Ps=set(P);sl={0:[],1:[]}
    for i,v in enumerate(P):
        w=[x for x in G[v] if x not in Ps]
        if w: sl[i%2].append((T-i//2,w[0]))
    e=max((0,1),key=lambda q:sum(d>=s0*s0 for d,_ in sl[q]));far=[t for t in sl[e] if t[0]>=s0*s0];R.shuffle(far)
    nfar=len(far)
    for v in range(-1,s0):
        k=next((k for k,(d,w) in enumerate(far) if (1-e,v+d) not in U),None)
        assert k is not None,('a fails',v)
        d,w=far.pop(k);put(w,1-e,v+d);places.add(v)
    early=[(q,u) for q in(0,1) for u in range((s0+1)//2)]
    near=ball(G,lab,4);E=[(a,b) for a in G for b in G[a] if a<b];R.shuffle(E);it=iter(E);nb=[]
    for q,u in early:
        for a,b in it:
            if a not in near and b not in near: break
        else: raise Exception('no far edge')
        if R.random()<.5: a,b=b,a
        while 1:
            g=R.randrange(s0*s0,3*s0*s0+1)
            if (1-q,g) not in U and u+g not in places: break
        put(a,q,u);put(b,1-q,g);places.add(u+g);near|=ball(G,[a,b],4);nb.append((a,b))
    assert len(set(lab.values()))==len(lab) and all(0<=x<=N for x in lab.values())
    L=[abs(lab[a]-lab[b]) for a in lab for b in G[a] if b in lab and a<b];assert len(L)==len(set(L))
    assert all(N-2*T-v in set(L) for v in range(-1,s0))
    assert all((q,u) in U for q,u in early)
    far_el=[u for q,u in U if u>(s0+1)//2]+[z for z in places if z>=s0]
    assert min(far_el)>=s0*s0-1 and len(far_el)<=4*s0
    # boundary of B
    B=set(lab);W=ball(G,B,1);seen=set(W);best=(0,0)
    for x in G:
        if x not in seen:
            seen.add(x);st=[x];sz=0;bd=0
            while st:
                a=st.pop();sz+=1
                for y in G[a]:
                    if y in W: bd+=1
                    elif y not in seen: seen.add(y);st.append(y)
            best=max(best,(sz,bd))
    # repair: also remove the closed neighbourhoods of the branch points of the subtree spanning B
    deg={x:len(G[x]) for x in G};gone=set();q=[x for x in G if deg[x]==1 and x not in B]
    while q:
        x=q.pop();gone.add(x)
        for y in G[x]:
            if y not in gone:
                deg[y]-=1
                if deg[y]==1 and y not in B: q.append(y)
    Z={x for x in G if x not in gone and x not in B and sum(y not in gone for y in G[x])>=3}
    W2=ball(G,B|Z,1);seen=set(W2);mx=0
    for x in G:
        if x not in seen:
            seen.add(x);st=[x];bd=0
            while st:
                a=st.pop()
                for y in G[a]:
                    if y in W2: bd+=1
                    elif y not in seen: seen.add(y);st.append(y)
            mx=max(mx,bd)
    return nfar,len(far_el),len(early),best,mx
for s0 in (4,6,8):
    T2=max(200,8*s0*s0+8*s0)
    for name,mk in [('comb',lambda:comb(30000,T2)),('bare9',lambda:comb(40000,T2*8,bare=9)),('core',lambda:core(130000,T2))]:
        ok=0
        for seed in range(5):
            random.seed(seed);G,P=mk();o=run(G,P,s0,seed);ok+=1
        print('s0=%d %s ok %d/5; slots %d, far elements %d (4s0=%d), early %d, (size, boundary edges) of big far component %s, max boundary after repair %d'%((s0,name,ok)+o[:2]+(4*s0,)+o[2:]),flush=True)
