# thin.py SEED COUNT NMIN NMAX : random T' + y, y on ANY kind of node p other than v, deg v = 3 (or more without a leaf on v), no node of T' other than v with 2 leaves
import sys,random; from plant import parse; R=random.Random(sys.argv[1]); c,a,b=map(int,sys.argv[2:5]); S=set()
while len(S)<c:
    n=R.randint(a,b)-1; ch=[[] for _ in range(n)]; w=R.choice([0,1,3]); d=R.choice([3,3,3,4])
    for i in range(1,n):
        while 1:
            u=0 if i<=d else (R.randrange(1,i) if R.random()<.5 or w==0 else R.randrange(max(1,i-w),i))
            if i<=d or len(ch[u])<R.choice([1,2,2,3]): break
        ch[u].append(i)
    # repair: a second leaf on a node is moved to the end of its twin
    for u in range(1,n):
        l=[x for x in ch[u] if not ch[x]]
        for x in l[1:]: ch[u].remove(x); q=l[0]; 
        if len(l)>1:
            for x in l[1:]: ch[q].append(x); q=x
    if any(sum(not ch[x] for x in ch[u])>1 for u in range(1,n)): continue
    if len(ch[0])>3 and any(not ch[x] for x in ch[0]): continue
    p=R.randrange(1,n)
    def g(u): return '('+''.join(sorted([g(x) for x in ch[u]]+(['[]'] if u==p else [])))+')'
    S.add(g(0))
print('\n'.join(sorted(S)))
