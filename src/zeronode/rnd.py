import sys,random
n,m,seed=map(int,sys.argv[1:]); random.seed(seed)
for i in range(m):
    k=random.choice((1,2,3,5,99)); p=[]  # attachment windows: long thin to bushy; also few-centre trees
    for v in range(1,n):
        p.append(random.randrange(max(0,v-k),v) if random.random()<.6 else random.choice(p) if p else 0)
    print(n,*p)
