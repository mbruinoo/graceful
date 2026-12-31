import sys,random,subprocess,tempfile,os,collections
import numpy as np
from build import build
from lemma3 import handout
sys.setrecursionlimit(10000)
def suppress(E):
    G=collections.defaultdict(list)
    for a,b,l in E: G[a].append((b,l));G[b].append((a,l))
    for x in list(G):
        if len(G[x])==2:
            (a,l),(b,m)=G.pop(x);G[a].remove((x,l));G[b].remove((x,m));G[a].append((b,l+m));G[b].append((a,l+m))
    return G
def canon(G):
    def rec(x,p): return tuple(sorted((l,rec(y,x)) for y,l in G[x] if y!=p))
    return min(rec(x,None) for x in G if len(G[x])>1)
def case(name,edges,side,lost,z2,z=None,fixed=False,order=None,R=60000,seed=1,want=(),control=False,cheat=0):
    """edges between special nodes; side: string of nodes on side 1; lost: node -> list"""
    r=random.Random(seed);X=sorted({x for e in edges for x in e});sd={x:int(x in side) for x in X}
    lost={x:lost.get(x,[0]) for x in X};deg=collections.Counter(x for e in edges for x in e)
    W=[r.uniform(.8,1.4) for _ in edges];tot=243*R+r.randrange(486)
    S=[]
    # node x may be a cluster u_0..u_H (list of H+1 numbers of lost leaves): the first stretch that names it begins at
    # u_0, the second at u_H; at an end node (z2) the stretch begins at u_H
    met=set();at=[]
    for (a,b),t in zip(edges,W):
        p=[];l=int(tot*t/sum(W))
        for x in (a,b): p.append((x,len(lost[x])-1 if deg[x]==1 or x in met else 0));met.add(x)
        S.append((a,b,l+(l+sum(sd[x]+j for x,j in p))%2));at.append((*p,S[-1][2]))
    plan,used=handout(sd,deg,{x for x in X if any(lost[x])},z2,z,fixed,order);assert set(want)<=used,used
    rows=plan['rows'];r.shuffle(rows)
    print(name,'| Lemma 3:',', '.join(sorted(used)) or 'nothing to do','| centre',plan['centre'],'z2',z2,'| rows',rows,'| lost',{x:v for x,v in lost.items() if any(v)},flush=True)
    N,E=build(dict(nodes={x:(sd[x],lost[x]) for x in X},stretches=S),plan,seed=seed,log=lambda s:print(s,flush=True))
    if control:                     # the checks must refuse a tree with one edge moved
        E[len(E)//2,1]+=1
    f=os.path.join(tempfile.gettempdir(),'pendB_%d.bin'%os.getpid());E.tofile(f)
    here=os.path.dirname(os.path.abspath(__file__))
    o=subprocess.run([os.path.join(os.environ.get('BIN',here),'final'),f],capture_output=True,text=True);os.remove(f)
    if o.returncode: print('  WRONG',o.stdout);return False
    B=suppress([tuple(map(int,l.split())) for l in o.stdout.splitlines()])
    Q=list(at)                      # the wanted tree
    for x in X:
        for j,n in enumerate(lost[x]):
            if j: Q.append(((x,j-1),(x,j),1))
            Q+=[((x,j),(x,j,i),1) for i in range(n+cheat*(x==z2)-cheat*(x=='y'))]
    ok=canon(suppress(Q))==canon(B)
    print('  right: alpha-labelling, and it is the wanted tree' if ok else '  WRONG TREE',flush=True);return ok
res=[]
sel=sys.argv[1:]
def run(tag,*a,**k):
    if not sel or tag in sel: res.append(case(tag,*a,**k))
# p1,p2 plain with 3 neighbours, one own leaf each; y leafy with 4; x leafy with 2
run('pair',[('a','p1'),('b','p1'),('p1','x'),('x','p2'),('p2','y'),('p2','d'),('y','e'),('y','f'),('y','g')],'xy',
    dict(y=[7],x=[400],g=[300]),'g',want=['pair'])
# v plain with 3; y leafy with 4 neighbours, one own given leaf and one other; everything else on v's side
run('alpha',[('a','v'),('b','v'),('v','y'),('y','c'),('y','d'),('y','e')],'c',dict(y=[250],d=[3]),'d',z='a',order='acebd',want=['alpha'])
run('beta',[('a','v'),('b','v'),('v','y'),('y','c'),('y','d'),('y','e')],'',dict(y=[9],d=[500]),'d',want=['beta'])
run('last',[('a','y'),('b','y'),('c','y'),('y','x'),('x','d')],'cx',dict(y=[31],x=[1],d=[2]),'d',z='b',want=['last'])
run('odd5',[('a','y'),('b','y'),('c','y'),('d','y'),('y','e')],'',dict(y=[1000]),'e')
run('P2',[('a','u'),('b','u'),('u','v'),('v','c'),('v','d')],'uc',dict(u=[1],v=[600],a=[5],d=[700]),'d',z='a',fixed=True,seed=4)
# own lead: pieces of caterpillar.  x: 12 nodes in a row; the end d too
run('cluster',[('a','v'),('b','v'),('v','x'),('x','y'),('y','c'),('y','d')],'vb',
    dict(x=[3,0,50,1,1,2,0,0,300,4,1,6],y=[2],d=[5,0,1,1,40,2]),'d')
run('cluster2',[('a','u'),('b','u'),('u','v'),('v','x'),('x','c'),('v','d')],'uc',
    dict(u=[4],v=[60],x=[2,0,9],a=[5,0,30,1],d=[70,1,1,0,8]),'d',z='a',fixed=True,seed=9)
print(sum(res),'of',len(res),'trees right');
if not sel:
    print('controls, both must be refused:')
    L=[('a','v'),('b','v'),('v','y'),('y','c'),('y','d')];k=dict(y=[3],d=[5])
    x=case('one edge moved',L,'',k,'d',control=True),case('one lost leaf counted at the wrong node',L,'',k,'d',cheat=1)
    print('  refused' if x==(False,False) else '  CONTROL FAILED');res.append(x==(False,False))
sys.exit(not all(res))
