"""Section 4: the order (Lemma 1) and the start (Lemma 2) on real trees.  Random trees with degrees <= D and bare stretches, a node q and its neighbours kept back, a path with many branch nodes (put in by hand if s0 asks for it).
Checks: labels -1..s0-1 of places and the early numbers used once; W: every component of the rest has at most 2 edges to W; the order: open edges / sqrt(s), leaf share of windows.
Expected before the run: always succeeds; at most 2 edges; open edges below about 10*sqrt(s); leaf share of windows close to that of the tree."""
import random,math,networkx as nx
def tree(n,D,sub,seed,back):
    r=random.Random(seed);G=nx.Graph();dg={0:0};av=[0];k=1
    while k<n:
        i=r.randrange(len(av));v=av[i];w=k;k+=1;l=r.choice((0,0,sub));p=v
        for _ in range(l): G.add_edge(p,k);dg[k]=2;p=k;k+=1
        G.add_edge(p,w);dg[w]=1;dg[v]+=1;av.append(w)
        if dg[v]>=D: av[i]=av[-1];av.pop()
    p=0
    for i in range(back):
        for _ in range(r.choice((1,1,3))): G.add_edge(p,k);p=k;k+=1
        c=k;k+=1;G.add_edge(p,c)                                       # side branch
        for _ in range(r.randrange(3)): G.add_edge(c,k);k+=1
    return G,p
def start(G,F,P,s0,r):
    P=P[:len(P)//2*2];T=len(P)//2;num={v:(i%2,i//2-T) for i,v in enumerate(P)};S=set(P);used=set(num.values());pl=set(range(-2*T,-1))
    sl=[(num[v][0],-num[v][1],w) for v in P for w in F[v] if w not in S];e=max((0,1),key=lambda q:sum(t[0]==q for t in sl));seen=set();far=[]
    for q,i,w in sl:
        if q==e and i>=s0*s0 and i not in seen: seen.add(i);far.append((i,w))
    r.shuffle(far)
    for z in range(-1,s0):
        k=next(k for k,(i,w) in enumerate(far) if (1-e,z+i) not in used);i,w=far.pop(k);num[w]=(1-e,z+i);used.add((1-e,z+i));pl.add(z)
    early=[(q,0) for q in(0,1)]+[(q,u) for q in(0,1) for u in range(1,s0) if r.random()<min(1,max(0,(.55*s0-u)/(.1*s0)))];near=set()
    for v in num: near|=set(nx.single_source_shortest_path_length(F,v,4))
    E=list(F.edges())
    for q,u in early:
        while 1:
            a,b=r.choice(E);g=r.randrange(s0*s0,3*s0*s0)
            if a not in near and b not in near and (1-q,g) not in used and u+g not in pl: break
        num[a]=(q,u);num[b]=(1-q,g);used|={(q,u),(1-q,g)};pl.add(u+g);near|=set(nx.single_source_shortest_path_length(F,a,5))
    N=G.number_of_nodes()-1;lab={v:T+u if q==0 else N-T-u for v,(q,u) in num.items()};L=[abs(lab[a]-lab[b]) for a,b in F.subgraph(lab).edges()]
    assert len(set(lab.values()))==len(lab) and len(set(L))==len(L) and set(range(N-2*T-s0+1,N+1))<=set(L);return set(num),T
def hullW(F,B):
    H=F.copy();dq=[v for v in H if H.degree(v)<=1 and v not in B]
    while dq:
        v=dq.pop()
        if v not in H: continue
        nb=list(H[v]);H.remove_node(v);dq+=[x for x in nb if x not in B and H.degree(x)<=1]
    Z=[v for v in F if v not in B and sum(x in H for x in F[v])>=3];W=set(B)|set(Z)
    return W|{x for v in W for x in F[v]},len(Z)
def order(F,leaf,stop):
    out=[];S=set(F)
    while len(S)>stop:
        H=F.subgraph(S);L=math.isqrt(len(S));pcs=[]
        for c in nx.connected_components(H):
            root=next(iter(c));par={root:None};o=[root]
            for v in o:
                for x in H[v]:
                    if x!=par[v]: par[x]=v;o.append(x)
            sub={v:[v] for v in c}
            for v in reversed(o):
                if len(sub[v])>=L or par[v] is None: pcs.append(sub[v])
                else: sub[par[v]]+=sub[v]
        vec=[(len(p),sum(v in leaf for v in p),sum(x not in S for v in p for x in F[v]),1) for p in pcs];mx=[max(1,max(v[i] for v in vec)) for i in range(4)];me=[sum(v[i] for v in vec)/len(vec) for i in range(4)]
        left=set(range(len(pcs)));dev=[0]*4;seq=[]
        while left:                                                      # greedy in place of Steinitz' lemma
            b=min(left,key=lambda j:max(abs(dev[i]+(vec[j][i]-me[i])/mx[i]) for i in range(4)));left.remove(b);dev=[dev[i]+(vec[b][i]-me[i])/mx[i] for i in range(4)];seq+=pcs[b]
        half=len(S)//2;out=seq[half:]+out;S=set(seq[:half])
    return list(S)+out
if __name__=='__main__':
    for s0,back in((4,170),(6,330)):
        worst=0;op=0;lo=9
        for seed in range(10):
            r=random.Random(seed);G,end=tree(9000,4,3,seed,back);q=max((v for v in G if G.degree(v)%2==0 and v!=0),key=G.degree);F=G.copy();F.remove_nodes_from([q]+list(G[q]))
            C=next(c for c in nx.connected_components(F) if end in c);FC=F.subgraph(C);d=nx.single_source_shortest_path(FC,end);P=max(d.values(),key=lambda p:sum(FC.degree(v)>2 for v in p))
            B,T=start(G,F,P,s0,r);W,z=hullW(F,B);R=F.copy();R.remove_nodes_from(W);leaf={v for v in G if G.degree(v)==1}
            for c in nx.connected_components(R): worst=max(worst,sum(x in W for v in c for x in F[v]))
            big=max(nx.connected_components(R),key=len);H=F.subgraph(big);o=order(H,leaf,4);pos={v:i for i,v in enumerate(o)};share=sum(v in leaf for v in o)/len(o);cr=[0]*(len(o)+1)
            for a,b in H.edges(): cr[min(pos[a],pos[b])+1]+=1;cr[max(pos[a],pos[b])+1]-=1
            c=0
            for s in range(1,len(o)):
                c+=cr[s]
                if s>=16: op=max(op,c/s**.5)
            pre=[0]
            for v in o: pre.append(pre[-1]+(v in leaf))
            for s in range(100,len(o)-1,37):
                w=max(30,int(s**.75))
                if s+w<len(o): lo=min(lo,(pre[s+w]-pre[s])/w/share)
        print('s0=%d: 10 of 10 starts; most edges of a component to W: %d; open edges <= %.1f sqrt(s); least window leaf share / leaf share of the piece %.2f'%(s0,worst,op,lo))
