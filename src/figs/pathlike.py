"""figures/pathlike.png: (left) one bare path filling a block with two holes, with the slack at each level; (right) a real graceful tree built by attaching longer and longer paths, and its linear diagram.
Also checks the lengthening theorem of src/blurred/PATHLIKE.md on random builds.  Everything drawn is re-checked."""
import random,sys;import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import networkx as nx
sys.setrecursionlimit(10000)
def fill(low,high,pl,ends):
    """edges (low x, high y), x+y = each place once, a Hamilton path with the given ends; exact search, places upwards"""
    need={(0,x):2 for x in low};need.update({(1,y):2 for y in high})
    for e in ends: need[e]-=1
    if min(need.values())<1: return None
    par={k:k for k in need};out=[];ml,mh=max(low),max(high)
    def fd(x):
        while par[x]!=x:x=par[x]
        return x
    cnt=[0]
    def rec(i):
        cnt[0]+=1
        if cnt[0]>2*10**6: raise TimeoutError
        if i==len(pl):return True
        z=pl[i]
        for (s,u),n in need.items():
            if n and u+(ml if s else mh)<z:return False
        for x in sorted(low,key=lambda x:abs(2*x-z)):
            y=z-x
            if (1,y) in need and need[0,x] and need[1,y]:
                p,q=fd((0,x)),fd((1,y))
                if p!=q:
                    par[p]=q;need[0,x]-=1;need[1,y]-=1;out.append((x,y))
                    if rec(i+1):return True
                    out.pop();par[p]=p;need[0,x]+=1;need[1,y]+=1
        return False
    return out if rec(0) else None
def block(m,f):
    """path of m nodes on a full block, its start at number f of side 0; side 0 has ceil(m/2) numbers"""
    a=(m+1)//2;b=m//2;g=a*(a-1)+b*(b-1)-(m-1)*(m-2)//2-f
    return fill(range(a),range(b),range(m-1),[(0,f),((m+1)%2,g)]) if m>1 else []
def build(sizes,R,pick=None):
    """returns (tree on (side,number), piece of each node); sizes: nodes of the paths"""
    n=[0,0];G=nx.Graph();part={}
    for i,m in enumerate(sizes):
        if i==0: s=0;f=(m+1)//2-1 if m>1 else 0
        else:
            v=pick(G,n,i) if pick else R.choice(sorted(G)); s=1-v[0]; f=n[v[0]]-1-v[1]
            if m<2*f+1 or m==4*f+1: return None
        E=block(m,f); base=dict(enumerate(n)); nd=lambda t,x:(t,base[t]+x)
        new=[nd(s,x) for x in range((m+1)//2)]+[nd(1-s,x) for x in range(m//2)]
        for w in new: G.add_node(w);part[w]=i
        for x,y in E: G.add_edge(nd(s,x),nd(1-s,y))
        if i: G.add_edge(v,nd(s,f))
        n[s]+=(m+1)//2;n[1-s]+=m//2
    N=len(G)-1;H=nx.relabel_nodes(G,{(s,x):(x if s==0 else N-x) for s,x in G})
    assert nx.is_tree(H) and sorted(H)==list(range(N+1)) and sorted(abs(a-b) for a,b in H.edges())==list(range(1,N+1))
    return H,{(x if s==0 else N-x):p for (s,x),p in part.items()}
if __name__=='__main__':
    R=random.Random(3);ok=0
    for _ in range(300):
        m0=R.randint(1,3);S=[m0]
        while sum(S)<9: 
            m=2*sum(S)+R.randint(0,3)
            if m%4!=1: S.append(m)
        assert build(S,R);ok+=1
    print('lengthening theorem: %d random builds, all graceful (re-checked)'%ok)
    # left picture: block 8+8, number hole low 5, place hole 6
    low=[x for x in range(8) if x!=5];high=list(range(8));best=None
    for q in range(2,11):
        pl=[z for z in range(15) if z!=q];pl=pl[:14]
        E=2*(sum(low)+sum(high))-sum(pl)
        for e in high:
            f=E-e
            if f in high and f!=e:
                u=[[x for x in low for _ in(0,1)],sorted([y for y in high for _ in(0,1)])];u[1].remove(e);u[1].remove(f);W=0;w=[]
                for k,z in enumerate(pl): W+=z-u[0][k]-u[1][k];w.append(W)
                if min(w)>=0 and not best:
                    r=fill(low,high,pl,[(1,e),(1,f)])
                    if r: best=(q,pl,r,w,e,f)
    q,pl,r,w,e,f=best;print('block: number hole low 5, place hole',q,'ends high',e,f,'slack',w);assert sorted(x+y for x,y in r)==pl
    H,part=build([3,8,24],R,lambda G,n,i:(0,1) if i==1 else (1,3));N=len(H)-1;print('tree of',N+1,'nodes, leaves',sum(d==1 for _,d in H.degree()))
    C=['#1f6fb2','#d9822b','#3f8f6b'];fig,ax=plt.subplots(2,2,figsize=(15,9),gridspec_kw={'width_ratios':[1,1.35],'height_ratios':[1,1]})
    A=ax[0][0]
    for x,y in r: A.plot([x,y],[0,1],color=C[1],lw=1.6)
    for s,U in((0,low),(1,high)):
        for x in range(8):
            h=x not in U;A.scatter(x,s,s=210,color='w' if h else C[1],edgecolor='#999' if h else C[1],zorder=3);A.text(x,s,'' if h else str(x),ha='center',va='center',color='w',fontsize=9,zorder=4)
    A.text(-.6,0,'low',ha='right',va='center');A.text(-.6,1,'high',ha='right',va='center');A.set_xlim(-1.6,8);A.set_ylim(-.35,1.35);A.axis('off');A.set_title('One path fills a block with two holes: low 5 is missing (open ring),\nand no edge has the sum %d'%q,fontsize=11)
    A=ax[1][0];A.bar(pl,w,color=C[0],width=.7);A.set_xlabel('sum low + high of the edge (place)');A.set_ylabel('slack');A.set_title('The slack after each edge, shortest sums first: never below 0',fontsize=11);A.set_xticks(range(15));[A.spines[k].set_visible(False) for k in('top','right')];A.yaxis.get_major_locator().set_params(integer=True)
    A=ax[0][1];pos=nx.kamada_kawai_layout(H)
    for a,b in H.edges(): c=C[max(part[a],part[b])];A.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=c,lw=2,zorder=1);ax[1][1].add_patch(Arc(((a+b)/2,0),abs(a-b),abs(a-b)*.8,theta1=0,theta2=180,color=c,lw=1.6))
    for x in H: A.scatter(*pos[x],s=170,color=C[part[x]],zorder=2);A.text(*pos[x],str(x),ha='center',va='center',color='w',fontsize=7.5,zorder=3)
    A.axis('off');A.set_title('A graceful tree of %d nodes: paths of 3, 8 and 24 nodes, one attached to the next'%(N+1),fontsize=11)
    A=ax[1][1];A.scatter(range(N+1),[0]*(N+1),s=26,color=[C[part[x]] for x in range(N+1)],zorder=4);[A.text(x,-1.2,str(x),ha='center',fontsize=7) for x in range(N+1)];A.set_xlim(-1,N+1);A.set_ylim(-2,N*.4+1);A.axis('off');A.set_title('Its linear diagram: each path fills the next block of numbers and lengths exactly',fontsize=11)
    plt.tight_layout();plt.savefig('figures/pathlike.png',dpi=140)
