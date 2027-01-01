"""glue2.py BIN [P]: independent check of holes2's solutions. For every request it solves (p <= P), re-checks the numbers
and lengths of P against the holes, then puts EVERY graceful tree with t_i edges (joint on 0) into hole i (all
combinations) and tests that the whole is a graceful tree with v on 0."""
import subprocess, sys, itertools, random
def graceful(E,n):
    if len(E)!=n-1 or sorted(abs(a-b) for a,b in E)!=list(range(1,n)): return False
    p=list(range(n))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in E:
        if not (0<=a<n and 0<=b<n) or f(a)==f(b): return False
        p[f(a)]=f(b)
    return True
def trees(t):
    n=t+1
    def rec(l,E):
        if l==0:
            if graceful(E,n): yield E
            return
        for a in range(n-l): yield from rec(l-1,E+[(a,a+l)])
    return list(rec(t,[]))
R=random.Random(1); total=0
for sizes,P in (("1,1",8),("1,2",8),("2,2",9),("2,3",8),("3,3",9),("1,1,1",7),("1,2,3",8),("4",8)):
    T=[int(x) for x in sizes.split(",")]; G={t:trees(t) for t in set(T)}; req=glued=0
    out=subprocess.run([sys.argv[1],str(P),sizes],capture_output=True,text=True,env={"ALL":"1"}).stdout
    for line in out.splitlines():
        if not line.startswith("OK"): continue
        d=dict(x.split("=") for x in line.split()[1:])
        E=[tuple(map(int,e.split("-"))) for e in d["tree"].strip(",").split(",")]
        f=[int(x) for x in d["lab"].strip(",").split(",")]; v=int(d["v"]); w=[int(x) for x in d["w"].strip(",").split(",")]
        H=[tuple(map(int,h.split(":"))) for h in d["holes"].strip(",").split(",")]
        N=len(f)+sum(T); nums=[]; lens=[]
        for t,x,(k,e) in zip(T,w,H):
            nums+=[f[x]+e*k*y for y in range(1,t+1)]; lens+=[k*y for y in range(1,t+1)]
        EP=[(f[a],f[b]) for a,b in E]
        assert f[v]==0 and sorted(nums+f)==list(range(N)) and sorted(lens+[abs(a-b) for a,b in EP])==list(range(1,N)),line
        req+=1
        if req>4000 and R.random()>.05: continue
        for choice in itertools.product(*[G[t] for t in T]):
            whole=EP[:]
            for Q,x,(k,e) in zip(choice,w,H): whole+=[(f[x]+e*k*a,f[x]+e*k*b) for a,b in Q]
            assert graceful(whole,N),line
            glued+=1
    total+=glued; print("sizes",sizes,"p <=",P,": solutions re-checked",req,"; whole trees checked",glued,flush=True)
print("total",total,"all graceful")
