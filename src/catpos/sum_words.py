import random,sys
n,k,seed=map(int,sys.argv[1:4]);random.seed(seed)
def gen():
    while 1:
        cuts=sorted(random.sample(range(5,n*2//3),random.choice((0,1,2,3))));ph=[(random.choice((0,.1,.5,1,1,random.random())),random.choice((0,0,.1,.5,1,random.random()))) for _ in range(len(cuts)+1)]
        w='';l=n
        while l>0:
            i=len(w);a=sum(c<=i for c in cuts);z=random.random()<ph[a][i%2]
            if w[-2:]=='00':z=False
            if l==1:
                if w[-2:]=='00':break
                z=True
            w+='0' if z else '1';l-=1 if z else 2
        if l==0 and '0' in w[6:-6]:return w
for _ in range(k):print(gen())
