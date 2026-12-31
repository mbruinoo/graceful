"""figures/fronts.png: a real graceful tree whose longest lengths come from a start and one block: a path of 8 nodes, at each of them a hanging node with two leaves (fronts_blocks.txt, fork).  The grey rest is completed by a random search; the labelling is re-checked."""
import sys,os,re,random,time;sys.path.insert(0,'src/blurred')
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import networkx as nx
L=[l for l in open('src/blurred/fronts_blocks.txt') if l.startswith('FOUND fork')][0]
k,m=8,15;T=[(x[0],int(x[1:])) for x in re.findall(r'[LH]\d+',L.split(None,4)[4])]
Eb=[];p=None
for a in range(k):
    c=4*a;Eb+=([(p,c)] if p is not None else [])+[(c,c+1),(c+1,c+2),(c+1,c+3)];p=c
Es=[];p=None
for a in range(8):
    c=32+2*a;Es+=([(p,c)] if p is not None else [])+[(c,c+1)];p=c
assert len(T)==48
N=int(sys.argv[1]) if len(sys.argv)>1 else 66
num=lambda v:T[v][1] if T[v][0]=='L' else N-T[v][1]
A=[(num(a),num(b)) for a,b in Es];B=[(num(a),num(b)) for a,b in Eb]
assert len({x for e in A+B for x in e})==len(T)
def complete(seed,lim=20000):
    R=random.Random(seed);G=nx.Graph(A+B);G.add_nodes_from(range(N+1));comp={x:x for x in range(N+1)}
    have={abs(a-b) for a,b in A+B};lens=sorted(set(range(1,N+1))-have,reverse=True);steps=[0];out=[]
    full={x for e in A+B for x in e if G.degree(x)==1};par=list(range(N+1))
    for a,b in A+B:
        ra,rb=[next(iter(sorted(nx.node_connected_component(G,z)))) for z in(a,b)]
    for C in nx.connected_components(G):
        r=min(C)
        for x in C: par[x]=r
    def go(i,par):
        steps[0]+=1
        if steps[0]>lim: return False
        if i==len(lens): return True
        l=lens[i];O=[(x,x+l) for x in range(N+1-l) if par[x]!=par[x+l] and x not in full and x+l not in full];R.shuffle(O)
        O.sort(key=lambda e:-((G.degree(e[0])==0)+(G.degree(e[1])==0))+R.random())
        for x,y in O[:4]:
            q=[par[y] if z==par[x] else z for z in par];G.add_edge(x,y);out.append((x,y))
            if go(i+1,q): return True
            G.remove_edge(x,y);out.pop()
        return False
    return out if go(0,par) else None
t0=time.time();C=None;s=0
while C is None and time.time()-t0<100: s+=1;C=complete(s)
if C is None: sys.exit('no completion for N=%d after %d tries'%(N,s))
G=nx.Graph(A+B+C);assert nx.is_tree(G) and len(G)==N+1 and sorted(abs(a-b) for a,b in G.edges())==list(range(1,N+1))
print('N',N,'seed',s,'graceful tree with',N+1,'nodes; front lengths',sorted((abs(a-b) for a,b in A+B),reverse=True))
colr={}
for S,c in((A,'#1f6fb2'),(B,'#d1495b')):
    for a,b in S: colr[a]=colr[b]=c
fig,(u,w)=plt.subplots(1,2,figsize=(15,5.6),gridspec_kw={'width_ratios':[1,1.35]})
pos=nx.kamada_kawai_layout(G);ec=lambda a,b:colr[a] if (a,b) in FR or (b,a) in FR else '#b5b5b5';FR=set(A+B)
for a,b in G.edges(): u.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=ec(a,b),lw=2.2 if ec(a,b)!='#b5b5b5' else 1.2,zorder=1)
for x in G: u.scatter(*pos[x],s=130,color=colr.get(x,'#8a8a8a'),zorder=2);u.text(*pos[x],str(x),ha='center',va='center',color='w',fontsize=6,zorder=3)
u.axis('off');u.set_title('A graceful tree with %d nodes. Red: 8 forks\n(a node with two leaves and one further edge) on a path of 8 nodes'%(N+1),fontsize=11)
for a,b in sorted(G.edges(),key=lambda e:(e in FR or e[::-1] in FR)):
    l=abs(a-b);w.add_patch(Arc(((a+b)/2,0),l,l*.9,theta1=0,theta2=180,color=ec(a,b),lw=1.6 if ec(a,b)!='#b5b5b5' else .8))
w.scatter(range(N+1),[0]*(N+1),s=22,color=[colr.get(x,'#8a8a8a') for x in range(N+1)],zorder=3)
for x in range(0,N+1,4): w.text(x,-1.6,str(x),ha='center',fontsize=8)
w.set_xlim(-1,N+1);w.set_ylim(-2.5,N*.46+1);w.axis('off');w.set_title('Its linear diagram: blue (start) and red (block) have the 45 longest lengths,\nand one more',fontsize=11)
plt.tight_layout();plt.savefig('figures/fronts.png',dpi=140)
