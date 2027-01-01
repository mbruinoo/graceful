import subprocess, functools, itertools, random, os
def join(kids): return "(" + "".join(sorted(kids)) + ")"
def kids(s):
    out=[];d=0;a=1
    for i in range(1,len(s)-1):
        if s[i]=="(":
            if d==0:a=i
            d+=1
        else:
            d-=1
            if d==0:out.append(s[a:i+1])
    return out
def size(s): return len(s)//2
def glue(a,b): return join(kids(a)+kids(b))
@functools.lru_cache(None)
def rooted(n):
    """all rooted trees on n nodes"""
    return sorted(set(join(f) for f in forests(n-1,n-1)))
@functools.lru_cache(None)
def forests(total,maxpart):
    if total==0: return [()]
    out=set()
    for k in range(1,min(total,maxpart)+1):
        for t in rooted(k):
            for rest in forests(total-k,k):
                out.add(tuple(sorted((t,)+rest)))
    return sorted(out)
leaf="()"
def star(k): return join([leaf]*k)              # root at centre
def D(a,b): return join([star(a),star(b)])
def plant(t,L):
    for _ in range(L): t=join([t])
    return t
def divisor_ok(a,b):
    m=a+b+2
    return any(x==m//d-2+j for d in range(1,m//2+1) if m%d==0 for j in range(d) if d%2==0 or j%2==0 for x in (a,b))
def is_exc(g):
    """g = rooted D(a,b) failing the divisor rule"""
    k=kids(g)
    if len(k)!=2 or any(c!=leaf for t in k for c in kids(t)): return False
    return not divisor_ok(len(kids(k[0])),len(kids(k[1])))
class Z:
    def __init__(self,exe):
        self.p=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
        self.memo={}
    def __call__(self,t,cap=0,lim=0):
        if size(t)==1: return 1,0
        if t in self.memo:
            return self.memo[t],0
        self.p.stdin.write(f"{cap} {lim} {t}\n"); self.p.stdin.flush()
        c,s=map(int,self.p.stdout.readline().split())
        if s==0: self.memo[t]=c
        return c,s
