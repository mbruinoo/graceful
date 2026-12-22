"""Does the tree (root v, on slot 0) have a line with a nest: a branch C of 2..K nodes on consecutive slots, everything else passing over it?
Equivalent: T - C has a line with a throat, v on 0, and the node w that carries C stands at a depth t which the root of C can take.
stdin: tree [name]; usage: hard.py K SECONDS   prints YES (line checked) / NO (every C refuted) / ?"""
import sys,time
from pysat.solvers import Solver
from pysat.card import CardEnc
from threading import Timer
K=int(sys.argv[1]);TL=float(sys.argv[2])
def parse(s):
    par=[];st=[]
    for c in s:
        if c=='(': par.append(st[-1] if st else -1);st.append(len(par)-1)
        elif c==')': st.pop()
    return par
def corelines(par): # root label t -> a line of C with own lengths 1..m-1
    m=len(par);o={};pos=[-1]*m
    def rec(i,us,ul):
        if i==m: o.setdefault(pos[0],pos[:]);return
        for s in range(m):
            if us>>s&1: continue
            if i: 
                l=abs(s-pos[par[i]])
                if ul>>l&1: continue
            else:l=0
            pos[i]=s;rec(i+1,us|1<<s,ul|(1<<l if i else 0))
    rec(0,0,0);return o
def alpha(nodes,par,w,ts):
    n=len(nodes);col={0:0}
    for u in nodes[1:]: col[u]=1-col[par[u]]
    p=sum(col[u]==0 for u in nodes);R={0:range(p),1:range(p,n)};x={};k=0
    for u in nodes:
        for s in R[col[u]]: k+=1;x[u,s]=k
    y={}
    for u in nodes[1:]:
        for l in range(1,n): k+=1;y[u,l]=k
    cl=[[x[0,0]]]
    def ex1(v):
        nonlocal k
        e=CardEnc.equals(v,1,top_id=k,encoding=1 if len(v)>5 else 0);k=max(k,e.nv);cl.extend(e.clauses)
    for u in nodes: ex1([x[u,s] for s in R[col[u]]])
    for s in range(n): ex1([x[u,s] for u in nodes if (u,s) in x])
    for u in nodes[1:]:
        ex1([y[u,l] for l in range(1,n)]);q=par[u];a,b=(u,q) if col[u]==0 else (q,u)
        for s in R[0]:
            for r in R[1]: cl.append([-x[a,s],-x[b,r],y[u,r-s]])
    for l in range(1,n): ex1([y[u,l] for u in nodes[1:]])
    cl.append([x[w,(p-1-t if col[w]==0 else p+t)] for t in ts if (w,(p-1-t if col[w]==0 else p+t)) in x])
    if not cl[-1]: return None
    S=Solver('g4',bootstrap_with=cl);T=Timer(TL,lambda:S.interrupt());T.start();r=S.solve_limited(expect_interrupt=True);T.cancel()
    if r:
        M=set(v for v in S.get_model() if v>0);r={u:s for (u,s),v in x.items() if v in M}
        S.delete();return r,p,col
    S.delete();return None if r is False else '?'
for line in sys.stdin:
    a=line.split()
    if not a: continue
    par=parse(a[0]);n=len(par);ch=[[] for _ in par]
    for i in range(1,n): ch[par[i]].append(i)
    size=[1]*n
    for i in range(n-1,0,-1): size[par[i]]+=size[i]
    seen=set();open_=0;res='NO';t0=time.time()
    B=sorted([i for i in range(1,n) if 2<=size[i]<=K],key=lambda i:size[i])
    for r in B:
        C=list(range(r,r+size[r]));cp=[-1]+[par[i]-r for i in C[1:]];nodes=[i for i in range(n) if not r<=i<r+size[r]]
        co=corelines(cp);w=par[r];z=alpha(nodes,par,w,sorted(co))
        if z=='?': open_+=1;continue
        if z is None: continue
        L,p,col=z;m=len(C);t=(p-1-L[w]) if col[w]==0 else L[w]-p
        F={u:s+(m if s>=p else 0) for u,s in L.items()}
        for i,u in enumerate(C): lab=co[t][i];F[u]=(p+m-1-lab) if col[w]==0 else p+lab
        assert F[0]==0 and sorted(F.values())==list(range(n)) and sorted(abs(F[i]-F[par[i]]) for i in range(1,n))==list(range(1,n)) and abs(F[r]-F[w])==m
        res=f'YES branch of {m} at depth {t}';break
    else:
        if open_: res=f'? ({open_} of {len(B)} branches open)'
    print(a[1] if len(a)>1 else '',n,res,f'{time.time()-t0:.1f}s',a[0],flush=True)
