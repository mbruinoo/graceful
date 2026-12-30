# every piece of one given tree (any side of any node, up to 3 nodes, any neighbour kept), and whether it goes back.
# python3 checktree.py k Q code
import sys, itertools
k,Q=int(sys.argv[1]),int(sys.argv[2]); code=sys.argv[3]
sys.argv=['x',str(k),str(Q),str(Q),'0']
src=open('close3.py').read(); src=src[:src.index('states={0:')]; exec(src)
adj=[[]]; st=[0]
for ch in '('+code+')':
    pass
st=[0]
for ch in code:
    if ch=='(':
        v=len(adj); adj.append([st[-1]]); adj[st[-1]].append(v); st.append(v)
    else: st.pop()
def side(v,u):  # nodes of the branch at v through neighbour u
    out={u}; todo=[(u,v)]
    while todo:
        a,p=todo.pop()
        for b in adj[a]:
            if b!=p: out.add(b); todo.append((b,a))
    return out
def enc(u,p): return '('+''.join(sorted(enc(w,u) for w in adj[u] if w!=p))+')'
dist={0:0}; todo=[0]
for a in todo:
    for b in adj[a]:
        if b not in dist: dist[b]=dist[a]+1; todo.append(b)
cuts=[]
for v in range(len(adj)):
    for r in range(1,len(adj[v])+1):
        for S in itertools.combinations(adj[v],r):
            nodes=set().union(*(side(v,u) for u in S))
            if len(nodes)<=Q and (not os.environ.get("DOWN") or all(dist[u]>dist[v] for u in S)): cuts.append((v,frozenset(nodes),''.join(sorted(enc(u,v) for u in S)),r==len(adj[v])-1))
def test(cs):
    base=dist[cs[0][0]]
    return good(tuple(sorted((f,(dist[v]-base)%2,full) for v,n,f,full in cs)))
found=[0,0,0]; print("nodes",len(adj),"cuts",len(cuts))
def rec(chosen,start,used,tot):
    if chosen and tot%k==0 and test(chosen): 
        print("PIECE at",len(chosen),"nodes,",tot,"edges:",[c[2] for c in chosen]); sys.exit()
    if len(chosen)==3: return
    for i in range(start,len(cuts)):
        v,n,f,full=cuts[i]
        if tot+len(n)<=Q and not (n&used) and v not in used and all(c[0] not in n for c in chosen):
            rec(chosen+[cuts[i]],i+1,used|n,tot+len(n))
rec([],0,set(),0)
print("no piece of up to 3 nodes and",Q,"edges")
