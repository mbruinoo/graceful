import sys, time, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from common import build, alpha_ok
from words import inclass, canon
def alpha(n,E,budget=None):
    adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    col=[None]*n; col[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if col[v] is None: col[v]=1-col[u]; st.append(v)
    sz=[col.count(0),col.count(1)]
    top=[0]
    def nv(): top[0]+=1; return top[0]
    x=[[nv() for i in range(sz[col[v]])] for v in range(n)]
    y=[[nv() for s in range(n-1)] for e in E]
    cl=[]
    def exactly1(L):
        c=CardEnc.equals(lits=L,bound=1,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],c.nv); cl.extend(c.clauses)
    for v in range(n): exactly1(x[v])
    for c in (0,1):
        for i in range(sz[c]): exactly1([x[v][i] for v in range(n) if col[v]==c])
    for k,(u,v) in enumerate(E):
        exactly1(y[k])
        for i in range(sz[col[u]]):
            for j in range(sz[col[v]]): cl.append([-x[u][i],-x[v][j],y[k][i+j]])
    for s in range(n-1): exactly1([y[k][s] for k in range(len(E))])
    # leaves on one node are interchangeable: order them
    for p in range(n):
        lv=[q for q in adj[p] if len(adj[q])==1]
        for a,b in zip(lv,lv[1:]):
            for i in range(sz[col[a]]):
                for j in range(i): cl.append([-x[a][i],-x[b][j]])
    with Cadical153(bootstrap_with=cl) as s:
        if not s.solve(): return None
        m=set(l for l in s.get_model() if l>0)
    num=[next(i for i in range(sz[col[v]]) if x[v][i] in m) for v in range(n)]
    assert alpha_ok(n,E,num) is not None
    return num
def parse(code):
    adj=[]; st=[]
    for ch in code:
        if ch=='(':
            v=len(adj); adj.append([])
            if st: adj[v].append(st[-1]); adj[st[-1]].append(v)
            st.append(v)
        else: st.pop()
    return adj
def tree_of_word(w):
    n,E,_,_=build(w+'e',True)
    return n,E
def adj_of(n,E):
    a=[[] for _ in range(n)]
    for u,v in E: a[u].append(v); a[v].append(u)
    return a
def listed():
    out={}
    import os
    for l in open(os.environ.get('ALPHA4_EXC') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../src/lobster/deg4/exceptions.txt')):
        if l.startswith('#'): continue
        f=l.split(); a=parse(f[1])
        if inclass(a): out[canon(a)]=(int(f[0]),f[2])
    return out
if __name__=="__main__":
    L=listed()
    print("listed exceptions in the class:",len(L), sorted(n for n,_ in L.values())[-12:],flush=True)
    t=time.time()
    for c,(n,w) in sorted(L.items(),key=lambda z:z[1]):
        a=parse(open('/dev/null').read()) if False else None
        m,E=tree_of_word(w[:-1])
        assert m==n and canon(adj_of(m,E))==c,(w,n)
        t0=time.time(); r=alpha(m,E)
        if r is not None: print("HAS ALPHA",n,w)
        if time.time()-t0>20: print("slow",n,w,time.time()-t0,flush=True)
    print("all checked, none labelled unless printed; %.0f s"%(time.time()-t))
