import subprocess
def size(n,E,f,z=None):
    assert sorted(f)==list(range(n))
    col=[None]*n;g=[[] for _ in range(n)]
    for u,v in E:g[u].append(v);g[v].append(u)
    col[0]=0;st=[0]
    while st:
        v=st.pop()
        for w in g[v]:
            if col[w] is None:col[w]=1-col[v];st.append(w)
    assert None not in col and len(E)==n-1
    A=[f[v] for v in range(n) if col[v]==0];B=[f[v] for v in range(n) if col[v]==1]
    assert not A or not B or max(A)<min(B) or max(B)<min(A), "not bipartite"
    if z is not None: assert f[z]==0
    return len({abs(f[u]-f[v]) for u,v in E})
class S:
    def __init__(s): s.p=subprocess.Popen(['./s'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    def solve(s,n,E,L,z=-1):
        s.p.stdin.write("%d %d %d "%(n,z,L)+" ".join("%d %d"%e for e in E)+"\n");s.p.stdin.flush()
        o=list(map(int,s.p.stdout.readline().split()))
        ok,b,f=o[0],o[1],o[2:]
        assert size(n,E,f,None if z<0 else z)==b
        return bool(ok),b,f
def endtree(k,q,r,s,t):
    E=[];n=1
    def new(p):
        nonlocal n
        E.append((p,n));n+=1;return n-1
    for _ in range(k):
        c=new(0)
        for h in range(3): new(new(c))
    for _ in range(q):
        m=new(0);new(m);new(m)
    for _ in range(r): new(new(new(0)))
    for _ in range(s): new(new(0))
    for _ in range(t): new(0)
    return n,E
def c34(n): return (3*n+3)//4
def T(s): return (5*s+1)//3 if s else 0
def alpha(q,r):
    th=1 if r%2==0 and r>0 else 0
    return (-(-7*(q+r)//3) if r<=2*q+1 else 2*q+(5*r+1)//2)-th
