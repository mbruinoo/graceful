import sys, random
sys.path.insert(0,'.')
exec(open('t_A3.py').read().split("tot=ok=0")[0])
random.seed(5)
cnt=bad=0
for it in range(4000):
    J=random.choice([4,5,6,7])
    r=random.randint(1,4)
    vs=sorted(random.sample(range(2,40),r),reverse=True)
    # random multiplicities summing to J with parity pattern
    ns=[1]*r
    for _ in range(J-r): ns[random.randrange(r)]+=1
    v=[x for x,n in zip(vs,ns) for _ in range(n)]
    rows=a3rows(J,v)
    if rows is None: continue
    cnt+=1
    st=deal_core(cores[J],rows)
    res=check_paths(st,v,3)
    if res: bad+=1; print('FAIL',J,v,res)
print('A3 random built',cnt,'bad',bad)
