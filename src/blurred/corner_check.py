"""CORNER.md: the start on real random trees.  Path P with many branch nodes, numbered back and forth; places -1..s0-1 (after the corner) by edges at old nodes; numbers of the early
stages by separate edges far out.  Checks: a partial labelling with all numbers and all lengths different, edges of the tree only, places and numbers all used.
Expected before the run: succeeds every time once the path has clearly more than 2*s0^2 + 8*s0 branch nodes."""
import random,math,sys
import networkx as nx
def tree(n,D,sub,seed):
    r=random.Random(seed);par=[None];dg=[0];av=[0]
    while len(par)<n:
        i=r.randrange(len(av));v=av[i];w=len(par);par.append(v);dg[v]+=1;dg.append(1);av.append(w)
        if dg[v]>=D: av[i]=av[-1];av.pop()
    G=nx.Graph((i,p) for i,p in enumerate(par) if p is not None)
    for a,b in list(G.edges()):                       # bare stretches
        k=r.choice((0,0,sub));
        if k: G.remove_edge(a,b);nx.add_path(G,[a]+[('s',a,b,i) for i in range(k)]+[b])
    return G
def longpath(G):
    a=max(nx.single_source_shortest_path_length(G,next(iter(G))).items(),key=lambda t:t[1])[0]
    d=nx.single_source_shortest_path(G,a);return max(d.values(),key=len)
def corner(G,P,s0,seed):
    r=random.Random(seed);P=P[:len(P)//2*2];T=len(P)//2;N=G.number_of_nodes()-1;num={}
    for i,v in enumerate(P): num[v]=(i%2,i//2-T)                       # (end, u); u<0: old
    S=set(P);slots={0:[],1:[]}
    for v in P:
        w=[x for x in G[v] if x not in S]
        if w: slots[num[v][0]].append((-num[v][1],v,w[0]))
    e=max((0,1),key=lambda q:len(slots[q]));far=[t for t in slots[e] if t[0]>=s0*s0];r.shuffle(far)
    used={num[v] for v in P};places=set(range(-2*T,-1));edges=[]
    for z in range(-1,s0):
        for k,(i,v,w) in enumerate(far):
            if (1-e,z+i) not in used: break
        else: return None
        far.pop(k);num[w]=(1-e,z+i);used.add(num[w]);places.add(z);edges.append((v,w))
    near=set(num)|{x for v in num for x in G[v]}
    A=[(q,u) for q in(0,1) for u in range(s0) if r.random()<min(1,max(0,(.55*s0-u)/(.1*s0)))]
    for q,u in A:
        while 1:
            l=r.choice(leaves);p=next(iter(G[l]))
            if l in near or p in near: continue
            g=r.randrange(s0*s0,3*s0*s0)
            if (1-q,g) in used or u+g in places: continue
            break
        num[l]=(q,u);num[p]=(1-q,g);used|={num[l],num[p]};places.add(u+g);near|={l,p}|set(G[p]);edges.append((l,p))
    lab={v:(T+u if q==0 else N-T-u) for v,(q,u) in num.items()}
    assert len(set(lab.values()))==len(lab) and min(lab.values())>=0 and max(lab.values())<=N
    H=G.subgraph(lab);L=[abs(lab[a]-lab[b]) for a,b in H.edges()];assert len(set(L))==len(L)
    assert set(range(N-2*T-s0+1,N+1))<=set(L);assert all(x in used for x in A)
    return T,len(A),H.number_of_edges(),nx.number_connected_components(H)
if __name__=='__main__':
    for s0,back in((4,120),(6,260),(8,420)):
        ok=0;out=None
        for seed in range(10):
            G=tree(6000,4,3,seed);G=nx.relabel_nodes(G,{v:('t',v) for v in G})
            Q=[('p',i) for i in range(back)];pr=Q[0];r=random.Random(seed)      # a path with branch nodes at random gaps, inside a random tree
            G.add_edge(('t',0),Q[0])
            for x in Q[1:]:
                k=r.choice((0,0,1,5));c=[pr]+[('b',x,i) for i in range(k)]+[x];nx.add_path(G,c);G.add_edge(x,('h',x));pr=x
            P=nx.shortest_path(G,Q[0],Q[-1]);leaves=[v for v in G if G.degree(v)==1];o=corner(G,P,s0,seed);ok+=o is not None;out=o or out
        print('s0=%d, %d branch nodes on the path: %d of 10 trees; last one: T=%d, early numbers %d, edges placed %d, components %d'%((s0,back,ok)+out))
