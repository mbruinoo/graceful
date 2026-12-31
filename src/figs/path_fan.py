"""The fan (PATHLIKE.md section 4.1, Lemma 6) : check of the formulas, and figures/path_fan.png with a real graceful tree that starts with a fan.
Found by a search over layer sizes; expected before the check: every place once, every number two edges except the last layer, paths only."""
import random,time,sys
from collections import Counter
import networkx as nx
def fan(J):
    """layers B_0..B_{2J}; returns edges (low,high), layers as (side,start,size)"""
    A=[0,0];lay=[];E=[]
    for i in range(2*J+1): lay.append((i%2,A[i%2],i+1));A[i%2]+=i+1
    for h in range(1,J+1):
        a=lay[2*h-2][1];b=lay[2*h-1][1];c=lay[2*h][1]
        for i in range(h):
            E+=[(a+h-1+i,b+i),(a+i,b+h+i)]
        for i in range(h): E+=[(c+h+1+i,b+i),(c+i,b+h+i)]
    return E,lay
for J in range(1,41):
    E,lay=fan(J);T=2*J*(J+1);assert sorted(x+y for x,y in E)==list(range(T))
    dl,dh=Counter(x for x,_ in E),Counter(y for _,y in E);a=lay[-1][1]
    assert a==J*J and all(dl[x]==2 for x in range(a)) and all(dl[x]==1 for x in range(a,a+2*J+1) if x!=a+J) and dl[a+J]==0 and all(dh[y]==2 for y in range(J*(J+1))) and len(dh)==J*(J+1)
    G=nx.Graph([(('l',x),('h',y)) for x,y in E]);assert nx.is_forest(G) and nx.number_connected_components(G)==J
    # slack at the end, compare T/2
    s=T*(T-1)//2-sum(sorted(x for x,_ in E))-sum(y for _,y in E);assert s==0
print('fan: J=1..40 all right; places 0..2J(J+1)-1, J paths, all numbers with two edges except the last layer of 2J+1')
if __name__=='__main__':
    J=2;E,lay=fan(J);N=int(sys.argv[1]) if len(sys.argv)>1 else 27
    base=[(x,N-y) for x,y in E];best=None;R=random.Random(4);t0=time.time()
    while time.time()-t0<60:
        G=nx.Graph();G.add_nodes_from(range(N+1));C=nx.utils.UnionFind(range(N+1))
        for a,b in base: G.add_edge(a,b);C.union(a,b)
        big=R.randrange(N+1)
        for l in range(N-len(E),0,-1):
            O=[(x,x+l) for x in range(N+1-l) if C[x]!=C[x+l] and G.degree(x)<(3 if x==big else 2) and G.degree(x+l)<(3 if x+l==big else 2)]
            if not O:break
            e=min(O,key=lambda e:abs(e[0]+e[1]-N)*.25+R.random()*3);G.add_edge(*e);C.union(*e)
        else:
            L=sum(d==1 for _,d in G.degree())
            if L==3: best=G;break
    if best is None: print('no tree found');sys.exit()
    G=best;assert nx.is_tree(G) and sorted(abs(a-b) for a,b in G.edges())==list(range(1,N+1));print('tree of',N+1,'nodes, leaves',[x for x in G if G.degree(x)==1],'branch',[x for x in G if G.degree(x)>2])
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    from matplotlib.patches import Arc
    F=nx.Graph(base);col={}
    for k,c in zip(sorted(nx.connected_components(F),key=min),('#d9822b','#2f7f6f')):
        for x in c: col[x]=c and ('#d9822b' if k is None else k)
    comp=sorted(nx.connected_components(F),key=min);cc=['#d9822b','#2f7f6f'];cl=lambda a,b:next((cc[i] for i,c in enumerate(comp) if a in c and b in c and F.has_edge(a,b)),'#b9c6d0')
    nc=lambda x:next((cc[i] for i,c in enumerate(comp) if x in c),'#6d8496')
    fig,ax=plt.subplots(1,3,figsize=(18,6),gridspec_kw={'width_ratios':[1,1,1.3]});u,v,w=ax
    E4,l4=fan(4);G4=nx.Graph([(('l',x),('h',y)) for x,y in E4]);pal=['#d9822b','#2f7f6f','#8a5fb0','#b8433f'];where={}
    for i,(s,a,k) in enumerate(l4):
        for r in range(k): where[('lh'[s],a+r)]=(r-(k-1)/2,-i)
    for i,c in enumerate(sorted(nx.connected_components(G4),key=lambda c:min(-where[z][1] for z in c))):
        for a,b in G4.subgraph(c).edges(): u.plot(*zip(where[a],where[b]),color=pal[i],lw=2)
    for (s,a),(x,y) in where.items(): u.scatter(x,y,s=170,color='#4a6b85' if s=='l' else 'white',edgecolor='#4a6b85',zorder=3);u.text(x,y,str(a),ha='center',va='center',fontsize=7,color='w' if s=='l' else 'k',zorder=4)
    u.set_title('The fan: rows of 1, 2, 3, … numbers\n(filled: low numbers; white: steps from the upper end)',fontsize=12)
    pos=nx.kamada_kawai_layout(G)
    for a,b in G.edges():
        c=cl(a,b);v.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=c,lw=3 if c!='#b9c6d0' else 1.8,zorder=1);l=abs(a-b);w.add_patch(Arc(((a+b)/2,0),l,l*.9,theta1=0,theta2=180,color=c,lw=2.4 if c!='#b9c6d0' else 1.2,zorder=3 if c!='#b9c6d0' else 1))
    for x in G: v.scatter(*pos[x],s=190,color=nc(x),zorder=2);v.text(*pos[x],str(x),ha='center',va='center',color='w',fontsize=7.5,zorder=3);w.scatter(x,0,s=28,color=nc(x),zorder=4);w.text(x,-1.2,str(x),ha='center',fontsize=7)
    v.set_title('A graceful tree with three leaves (%d nodes)\nthat contains the first two paths of the fan'%(N+1),fontsize=12)
    w.set_title('Its linear diagram: the fan makes the 12 longest edges',fontsize=12);w.set_xlim(-1,N+1);w.set_ylim(-2,N*.46+1);[z.axis('off') for z in ax]
    plt.tight_layout();plt.savefig('figures/path_fan.png',dpi=130)
