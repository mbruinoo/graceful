# gen.py (copied from src/pairrule/gen.py, unchanged logic): test trees as edge lines. usage: python3 gen.py KIND N COUNT SEED
#  KIND: random (uniform labelled, Pruefer), spider (3..6 legs, random lengths), lobster (spine, hairs of length <= 2),
#        tab (T(a,b,L): stars with a, b leaves on centres A, B joined through w, path of L edges on w), caterpillar
import sys, random
def randomtree(n,R):
    if n==2: return [(0,1)]
    seq=[R.randrange(n) for _ in range(n-2)]; deg=[1]*n
    for x in seq: deg[x]+=1
    E=[]
    for x in seq:
        leaf=min(i for i in range(n) if deg[i]==1); E.append((leaf,x)); deg[leaf]-=1; deg[x]-=1
    u,v=[i for i in range(n) if deg[i]==1]; E.append((u,v)); return E
def spider(n,R):
    k=R.randint(3,6); cuts=sorted(R.sample(range(1,n-1),k-1)); legs=[b-a for a,b in zip([0]+cuts,cuts+[n-1])]
    E=[]; nxt=1
    for L in legs:
        prev=0
        for _ in range(L): E.append((prev,nxt)); prev=nxt; nxt+=1
    return E
def lobster(n,R):
    E=[]; nxt=1; spine=[0]
    while nxt<n:
        r=R.random()
        if r<0.4 or len(spine)<2: E.append((spine[-1],nxt)); spine.append(nxt); nxt+=1
        elif r<0.7: E.append((R.choice(spine),nxt)); nxt+=1
        elif nxt+1<n: v=R.choice(spine); E.append((v,nxt)); E.append((nxt,nxt+1)); nxt+=2
        else: E.append((spine[-1],nxt)); nxt+=1
    return E
def tab(n,R):
    # n = a+b+L+3
    rest=n-3; L=R.randint(0,rest); a=R.randint(0,rest-L); b=rest-L-a
    A,B,w=0,1,2; E=[(A,w),(B,w)]; nxt=3
    for _ in range(a): E.append((A,nxt)); nxt+=1
    for _ in range(b): E.append((B,nxt)); nxt+=1
    prev=w
    for _ in range(L): E.append((prev,nxt)); prev=nxt; nxt+=1
    return E
def caterpillar(n,R):
    s=R.randint(2,n); E=[(i,i+1) for i in range(s-1)]
    for v in range(s,n): E.append((R.randrange(s),v))
    return E
kind,N,C,S=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); R=random.Random(S)
for _ in range(C):
    E=globals()["randomtree" if kind=="random" else kind](N,R); print(' '.join(f'{a}-{b}' for a,b in E))
