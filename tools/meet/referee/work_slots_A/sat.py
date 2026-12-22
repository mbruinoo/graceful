# sat.py : second method. One (branch, slot) as a SAT question, solved by an outside solver (python-sat).
# variables x[v,p] (node v on place p of its side) and y[e,s] (edge e has sum s); every sum exactly once.
# sat.py TREE SLOT [solver]   or   sat.py -f FILE [nmin]: all slots that balance allows and all.cpp refused
import sys
from multiprocessing import Pool
from pysat.solvers import Solver
def tree(m):
    par=[];st=[]
    for c in m:
        if c=='(': par.append(st[-1] if st else -1);st.append(len(par)-1)
        else: st.pop()
    return par
def ask(m,slot,name='cadical153',sym=True):
    par=tree(m);n=len(par);col=[0]*n
    for v in range(1,n): col[v]=1-col[par[v]]
    sz=[col.count(0),col.count(1)];cnt=0;x={};y={};cl=[]
    def new():
        nonlocal cnt;cnt+=1;return cnt
    for v in range(n):
        for p in range(sz[col[v]]): x[v,p]=new()
    for v in range(1,n):
        for s in range(n-1): y[v,s]=new()
    def one(L):
        cl.append(list(L))
        for i in range(len(L)):
            for j in range(i): cl.append([-L[i],-L[j]])
    for v in range(n): one([x[v,p] for p in range(sz[col[v]])])
    for c in (0,1):
        for p in range(sz[c]): one([x[v,p] for v in range(n) if col[v]==c])
    for v in range(1,n): one([y[v,s] for s in range(n-1)])
    for s in range(n-1): one([y[v,s] for v in range(1,n)])
    for v in range(1,n):
        u=par[v]
        for i in range(sz[col[u]]):
            for j in range(sz[col[v]]): cl.append([-x[u,i],-x[v,j],y[v,i+j]])
            for s in range(n-1):
                if not 0<=s-i<sz[col[v]]: cl.append([-x[u,i],-y[v,s]])
                else: cl.append([-x[u,i],-y[v,s],x[v,s-i]])
    cl.append([x[0,slot]])
    if sym: # only: leaves on the same node stand in order
        kids=[[v for v in range(n) if par[v]==u and v not in par] for u in range(n)]
        for k in kids:
            for a,b in zip(k,k[1:]):
                for p in range(sz[col[a]]):
                    for q in range(p): cl.append([-x[a,p],-x[b,q]])
    with Solver(name=name,bootstrap_with=cl) as S:
        r=S.solve()
        if not r: return None
        M=set(l for l in S.get_model() if l>0);pos=[next(p for p in range(sz[col[v]]) if x[v,p] in M) for v in range(n)]
    lab=[pos[v] if col[v]==0 else n-1-pos[v] for v in range(n)]
    assert sorted(lab)==list(range(n)) and sorted(abs(lab[v]-lab[par[v]]) for v in range(1,n))==list(range(1,n)) and pos[0]==slot
    return lab
def job(a): return a,ask(*a)
if __name__=='__main__':
    if sys.argv[1]=='-f':
        J=[];lo=int(sys.argv[3]) if len(sys.argv)>3 else 0
        for l in open(sys.argv[2]):
            m,f,s,b=l.split();f,s,b=int(f),int(s),int(b)
            if len(m)//2<lo: continue
            J+=[(m,p) for p in range((f+1)//2) if b>>p&1 and not s>>p&1] # one slot of each mirror pair
        no=0
        with Pool(4) as P:
            for a,r in P.imap_unordered(job,J):
                if r is None: no+=1
                else: print('DISAGREE',a,r)
        print(sys.argv[2],'asked',len(J),'no',no)
    else: print(ask(sys.argv[1],int(sys.argv[2]),*(sys.argv[3:4])))
