from mine import kids
SH=['()','(())','(()())','((()))','(()()())','((()()))','((())(()))','(((())))','((()()()))','(()()()()()())','((((()))))','((())())']
def add(adj,p,s):
    a=len(adj);adj.append([p]);adj[p].append(a)
    for c in kids(s):add(adj,a,c)
def gadget(rng):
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
