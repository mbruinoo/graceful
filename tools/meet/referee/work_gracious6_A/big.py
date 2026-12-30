import sys,random,time,collections
from mine import *
load(int(sys.argv[1]));seed=int(sys.argv[2]);rng=random.Random(seed)
SH=['()','(())','(()())','((()))','(()()())','((()()))','((())(()))','(((())))','((()()()))','(()()()()()())','((((()))))','((())())']
def add(adj,p,s):
    a=len(adj);adj.append([p]);adj[p].append(a)
    for c in kids(s):add(adj,a,c)
def gadget():
    n=rng.choice([1,2,3,5,8,15,30,60]);adj=[[]]
    style=rng.randrange(4)
    for i in range(1,n):
        p=i-1 if style==0 else rng.randrange(i) if style==1 else 0 if style==2 else (i-1)//rng.choice([2,3,7])
        for _ in range(rng.choice([1,1,1,2,3]) if style==0 else 1):
            pass
        adj.append([p]);adj[p].append(i)
    pal=rng.sample(SH,rng.randrange(1,4))
    every=rng.choice([1,2,3])
    for v in range(n):
        r=rng.randrange(3)
        if v%every and r:continue
        for _ in range(rng.choice([1,1,2,2,3,4,5,6,11,13])if rng.random()<.6 else 0):
            if len(adj)>400:break
            add(adj,v,rng.choice(pal))
    return adj
def rtree():
    n=rng.randrange(7,200);st=rng.randrange(4);adj=[[]]
    for v in range(1,n):
        if st==0:p=rng.randrange(v)
        elif st==1:p=max(0,v-1-(rng.randrange(1,4) if rng.random()<.3 else 0))
        elif st==2:p=min(rng.randrange(v),rng.randrange(v),rng.randrange(v))
        else:p=rng.choice([u for u in range(max(0,v-40),v) if len(adj[u])<3])
        adj.append([p]);adj[p].append(v)
    return adj
t0=time.time();N=0;bad=0;mx=0
while time.time()-t0<int(sys.argv[3]):
    a=gadget() if N%3 else rtree()
    if len(a)<8:continue
    N+=1;mx=max(mx,len(a)-1)
    try:run(a,rng)
    except NoPiece as e:
        bad+=1;print('NOPIECE',len(e.args[0])-1,e.args[0])
        if bad>3:break
print('seed',seed,'trees',N,'max edges',mx,'nopiece',bad,'lines used',len(used),'keys',len(keys),dict(stats))
