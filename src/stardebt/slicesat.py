"""Exact solver for Rule S (a SAT encoding for one tree and one slicing order). Needs: pip install python-sat networkx.
  python3 slicesat.py every 11        all slicing orders of all trees (stops at the first tree with a failing order)
  python3 slicesat.py sharp 16        sharper sentences: is there SOME order, for every tree of 4..16 nodes
  python3 slicesat.py policy 14       simple choices of the next end
  python3 slicesat.py big 900 sp2:24:1 bin:47:1 ...   one random order (seed) of a large tree, killed after 900 s
Every YES is re-checked from the definitions (check) before it is returned."""
import sys, time, ast, multiprocessing as mp, networkx as nx
import random, threading
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType

def stars(adj, alive):
    """centres that may be sliced; None if the rest is a star"""
    def far(s):
        d={s:0};q=[s]
        for v in q:
            for w in adj[v]:
                if w in alive and w not in d: d[w]=d[v]+1;q.append(w)
        return d,q[-1]
    _,a=far(next(iter(alive))); da,b=far(a); D=da[b]
    if D<=2: return None
    db,_=far(b)
    ends=[v for v in alive if da[v]==D or db[v]==D]
    return sorted({next(w for w in adj[v] if w in alive) for v in ends})

def order(adj,rng,pick=None):
    alive=set(range(len(adj)));seq=[]
    while True:
        cs=stars(adj,alive)
        if cs is None: return seq,alive
        c=rng.choice(cs) if not pick else pick(adj,alive,cs,rng)
        L=[w for w in adj[c] if w in alive and sum(x in alive for x in adj[w])==1]
        seq.append((c,L)); alive-=set(L)|{c}

def solve(adj,seq,maxruns=2,consec=True,extra=()):
    n=len(adj);top=[0]
    def new():
        top[0]+=1;return top[0]
    cl=[]
    X=[[new() for a in range(n)] for v in range(n)]
    E=[(u,v) for u in range(n) for v in adj[u] if u<v]; ei={e:i for i,e in enumerate(E)}
    Y=[[None]+[new() for d in range(1,n)] for e in E]
    def card(lits,k,eq=False):
        enc=CardEnc.equals if eq else CardEnc.atmost
        c=enc(lits=lits,bound=k,top_id=top[0],encoding=EncType.seqcounter)
        top[0]=max(top[0],c.nv);cl.extend(c.clauses)
    for v in range(n): card(X[v],1,True)
    for a in range(n): card([X[v][a] for v in range(n)],1,True)
    for i,(u,v) in enumerate(E):
        card(Y[i][1:],1,True)
        for a in range(n):
            for b in range(n):
                if a!=b: cl.append([-X[u][a],-X[v][b],Y[i][abs(a-b)]])
            cl.append([-X[u][a],-X[v][a]])
            for p,q in ((u,v),(v,u)):
                for d in range(1,n):
                    cl.append([-Y[i][d],-X[p][a]]+[X[q][b] for b in (a-d,a+d) if 0<=b<n])
    for d in range(1,n): card([Y[i][d] for i in range(len(E))],1,True)
    deg=[len(a) for a in adj]
    if consec:
        for c,L in seq:
            k=len(L)
            if k<2: continue
            true=[w for w in L if deg[w]==1]
            S=[new() for s in range(n-k+1)]
            cl.append(S)
            for w in L:
                for a in range(n):
                    cl.append([-X[w][a]]+[S[s] for s in range(max(0,a-k+1),min(a,n-k)+1)])
                    for s in range(n-k+1):
                        if not s<=a<s+k: cl.append([-S[s],-X[w][a]])
            card(S,1)
            for w,z in zip(true,true[1:]):   # true leaves of one star are interchangeable
                for a in range(n):
                    for b in range(a):
                        cl.append([-X[w][a],-X[z][b]])
    # rest lengths
    rest=list(range(len(E)));alive=set(range(n));prev=None
    for c,L in seq:
        alive-=set(L)|{c}
        R=[i for i in rest if E[i][0] in alive and E[i][1] in alive];rest=R
        if len(R)<=maxruns and not extra: continue
        Z=[0]+[new() for d in range(1,n)]
        for d in range(1,n):
            for i in R: cl.append([-Y[i][d],Z[d]])
            cl.append([-Z[d]]+[Y[i][d] for i in R])
        card(Z[1:],len(R),True)
        B=[]
        for d in range(1,n):
            b=new();B.append(b)
            cl.append([-Z[d],b] if d==1 else [-Z[d],Z[d-1],b])
        card(B,maxruns)
        if R and 'short' in extra: cl.append([Z[1]])
        if R and 'long' in extra: cl.append([Z[n-1]])
        if R and 'end' in extra: cl.append([Z[1],Z[n-1]])
        def atmost_runs(S,k,tag):   # numbers carried by the nodes S lie in at most k blocks
            U=[0]+[new() for a in range(n)]
            for a in range(n):
                for v in S: cl.append([-X[v][a],U[a+1]])
                cl.append([-U[a+1]]+[X[v][a] for v in S])
            C=[]
            for a in range(n):
                b=new();C.append(b)
                cl.append([-U[a+1],b] if a==0 else [-U[a+1],U[a],b])
            card(C,k)
        if 'num2' in extra: atmost_runs(alive,2,'num')
        if 'num3' in extra: atmost_runs(alive,3,'num')
        if 'wait2' in extra:
            W=[v for v in alive if any(w not in alive for w in adj[v])]
            if len(W)>2: atmost_runs(W,2,'wait')
        if 'splus' in extra:        # leaves and joint all above, or all below, the centre
            up=new()
            for w in L+[j for j in adj[c] if j in alive]:
                for a in range(n):
                    cl.append([-up,-X[c][a]]+[X[w][b] for b in range(a+1,n)])
                    cl.append([up,-X[c][a]]+[X[w][b] for b in range(a)])
    with Solver(name='cadical153',bootstrap_with=cl) as s:
        r=s.solve()   # no time limit inside: callers kill the process
        if not r: return False,None
        M=set(x for x in s.get_model() if x>0)
        f=[next(a for a in range(n) if X[v][a] in M) for v in range(n)]
    check(adj,seq,f,maxruns,consec)
    alive=set(range(n))
    for c,L in seq:
        alive-=set(L)|{c}
        ds={abs(f[u]-f[v]) for u,v in E if u in alive and v in alive}
        if ds:
            assert 'short' not in extra or 1 in ds
            assert 'long' not in extra or n-1 in ds
            assert 'end' not in extra or 1 in ds or n-1 in ds
        if 'num2' in extra: assert runs(f[v] for v in alive)<=2
        if 'num3' in extra: assert runs(f[v] for v in alive)<=3
        if 'wait2' in extra: assert runs(f[v] for v in alive if any(w not in alive for w in adj[v]))<=2
        if 'splus' in extra:
            x=[f[w]-f[c] for w in L]+[f[j]-f[c] for j in adj[c] if j in alive]
            assert all(d>0 for d in x) or all(d<0 for d in x)
    return True,f

def runs(s): s=set(s);return sum(x-1 not in s for x in s)
def check(adj,seq,f,maxruns=2,consec=True):
    n=len(adj);assert sorted(f)==list(range(n))
    E=[(u,v) for u in range(n) for v in adj[u] if u<v]
    assert sorted(abs(f[u]-f[v]) for u,v in E)==list(range(1,n))
    alive=set(range(n))
    for c,L in seq:
        assert c in stars(adj,alive)
        assert set(L)=={w for w in adj[c] if w in alive and sum(x in alive for x in adj[w])==1}
        if consec: assert runs(f[w] for w in L)==1
        alive-=set(L)|{c}
        assert runs(abs(f[u]-f[v]) for u,v in E if u in alive and v in alive)<=maxruns
    assert stars(adj,alive) is None

def mk(edges):
    n=len(edges)+1;adj=[[] for _ in range(n)]
    for a,b in edges: adj[a].append(b);adj[b].append(a)
    return adj

def spider(legs):
    E=[];i=1
    for l in legs:
        p=0
        for _ in range(l): E.append((p,i));p=i;i+=1
    return mk(E)
def binary(n): return mk([(i,(i-1)//2) for i in range(1,n)])
def comb(m,t):   # spine of m, a tooth of length t at each
    E=[(i-1,i) for i in range(1,m)];k=m
    for i in range(m):
        p=i
        for _ in range(t): E.append((p,k));p=k;k+=1
    return mk(E)
def starjoin(k,s,h=1):  # k stars with s leaves, hung on one node by paths of length h
    E=[];i=1
    for _ in range(k):
        p=0
        for _ in range(h): E.append((p,i));p=i;i+=1
        for _ in range(s): E.append((p,i));i+=1
    return mk(E)
def rand(n,seed):
    r=random.Random(seed);return mk([(i,r.randrange(i)) for i in range(1,n)])
FAM={'sp2':lambda m:spider([2]*m),'sp3':lambda m:spider([3]*m),'sp4':lambda m:spider([4]*m),'bin':binary,
 'comb2':lambda m:comb(m,2),'comb3':lambda m:comb(m,3),'comb4':lambda m:comb(m,4),'sj2':lambda k:starjoin(k,2),'sj3':lambda k:starjoin(k,3),
 'sj2h':lambda k:starjoin(k,2,2),'rand':lambda s:rand(30,s),'rand45':lambda s:rand(45,s)}

# every slicing order of every tree (orders that differ only by symmetry taken once)
def orders(adj):
    n=len(adj);seen=set();out=[]
    def canon(seq,alive):
        mark={}
        for t,(c,L) in enumerate(seq):
            mark[c]=(t,'c')
            for w in L: mark[w]=(t,'l')
        def f(v,p): return '('+str(mark.get(v,''))+''.join(sorted(f(w,v) for w in adj[v] if w!=p))+')'
        return min(f(v,-1) for v in range(n))
    def go(seq,alive):
        k=canon(seq,alive)
        if k in seen:return
        seen.add(k)
        cs=stars(adj,alive)
        if cs is None: out.append(seq);return
        for c in cs:
            L=[w for w in adj[c] if w in alive and sum(x in alive for x in adj[w])==1]
            go(seq+[(c,L)],alive-set(L)-{c})
    go([],set(range(n)));return out
def job_every(T):
    adj=[list(T[v]) for v in range(len(T))];bad=[];O=orders(adj)
    for s in O:
        r,_=solve(adj,s)
        if not r: bad.append((r,s))
    return len(O),bad,sorted(T.edges())
# which simple choices of the next end always work? orders allowed by each policy, all trees
def leaves(adj,alive,c): return sum(1 for w in adj[c] if w in alive and sum(x in alive for x in adj[w])==1)
def conf(adj,seq,key):
    alive=set(range(len(adj)))
    for c,L in seq:
        cs=stars(adj,alive);v={d:key(adj,alive,d) for d in cs}
        if v[c]!=min(v.values()): return False
        alive-=set(L)|{c}
    return True
POL={'fewest leaves':leaves,'most leaves':lambda *a:-leaves(*a),
 'joint of least degree':lambda adj,al,c:sum(sum(x in al for x in adj[w]) for w in adj[c] if w in al and sum(x in al for x in adj[w])>1),
 'joint of most degree':lambda adj,al,c:-sum(sum(x in al for x in adj[w]) for w in adj[c] if w in al and sum(x in al for x in adj[w])>1)}
def job_policy(T):
    adj=[list(T[v]) for v in range(len(T))];O=orders(adj);res=[bool(solve(adj,s)[0]) for s in O]
    out={'some order fails':not all(res),'no order works':not any(res)}
    for k,key in POL.items():
        m=[r for s,r in zip(O,res) if conf(adj,s,key)]
        assert m
        out[k+', every tie']=not all(m);out[k+', some tie']=not any(m)
    return out,sorted(T.edges())
SH={'length 1 stays':('short',),'longest length stays':('long',),'one of them stays':('end',),'numbers left in two blocks':('num2',)}
def job_sharp(a):
    T,keys=a;adj=[list(T[v]) for v in range(len(T))];O=orders(adj)
    return [k for k in keys if not any(solve(adj,s,extra=SH[k])[0] for s in O)],sorted(T.edges())

def one(fam,m,seed,q):
    adj=FAM[fam](m);seq,_=order(adj,random.Random(seed));r,f=solve(adj,seq);q.put((r,f,seq))

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=='big':
        T=float(sys.argv[2]);jobs=sys.argv[3:];run={}
        while jobs or run:
            while jobs and len(run)<4:
                j=jobs.pop(0);fam,m,seed=j.split(':');q=mp.Queue();p=mp.Process(target=one,args=(fam,int(m),int(seed),q));p.start();run[j]=(p,q,time.time())
            time.sleep(1)
            for j,(p,q,t) in list(run.items()):
                if not q.empty():
                    r,f,seq=q.get();print(j,len(f) if f else '?','YES' if r else 'UNSAT',f"{time.time()-t:.0f}s",flush=True);p.join();del run[j]
                elif time.time()-t>T: p.kill();print(j,'timeout',flush=True);del run[j]
    else:
        N=int(sys.argv[2]);keys=list(SH)
        with mp.Pool(4) as p:
            for n in range(4,N+1):
                G=nx.nonisomorphic_trees(n);tot={}
                if mode=='every':
                    for no,bad,E in p.imap_unordered(job_every,G,chunksize=4):
                        tot['orders']=tot.get('orders',0)+no
                        if bad: tot['bad']=tot.get('bad',0)+1;print('first failing order',n,E,bad[0])
                elif mode=='sharp':
                    for failed,E in p.imap(job_sharp,((T,tuple(keys)) for T in G),chunksize=4):
                        for k in failed:
                            if k not in tot: print('first fail',k,n,E)
                            tot[k]=tot.get(k,0)+1
                    keys=[k for k in keys if k not in tot]
                else:
                    for out,E in p.imap(job_policy,G,chunksize=4):
                        for k,v in out.items():
                            if v and not tot.get(k): print('first',k,n,E)
                            tot[k]=tot.get(k,0)+v
                print(n,tot,flush=True)
                if mode=='every' and tot.get('bad') or mode=='sharp' and not keys: break
