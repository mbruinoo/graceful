from base import *
def show(c): return ('[' if c[0] else '(')+''.join(map(show,c[1:]))+(']' if c[0] else ')')
for s in range(2,7):
    if s==6: continue
    S=skeletons(s); print(s,'inner nodes:',len(S),'skeletons')
    have={canon(P,p) for _,P,p,*_ in load(s)}
    print('   without a stored line:',[show(c) for c in S if c not in have],' stored but not in the list:',len(have-set(S)))
    for c,(P,p) in sorted(S.items(),key=lambda t:show(t[0])): print('   ',show(c),'least leaf numbers (v,...) ',least(P,p),'p =',p)
# second, different count: distinct pairs (rooted tree, orbit of p) through networkx
import networkx as nx
for s in range(2,7):
    n=0
    for T in nx.nonisomorphic_trees(s):
        reps=[]
        for v in T:
            for p in T:
                if p==v: continue
                G=T.copy(); nx.set_node_attributes(G,{u:0 for u in G},'c'); G.nodes[v]['c']=1; G.nodes[p]['c']=2
                if not any(nx.is_isomorphic(G,H,node_match=lambda a,b:a['c']==b['c']) for H in reps): reps.append(G)
        n+=len(reps)
    print('networkx count',s,n)
