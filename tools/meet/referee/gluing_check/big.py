# families near the exceptions and random pairs, larger sizes; count of the glued tree stops at the product
import sys,time,random,collections
from lib import *
exe,mode,budget=sys.argv[1],sys.argv[2],float(sys.argv[3])
z=Z(exe);t0=time.time();rng=random.Random(20270101)
LIM=20_000_000
stats=collections.Counter()
def zpart(t):
    if size(t)==1: return 1
    if t in z.memo: return z.memo[t]
    c,s=z(t,lim=5*LIM)
    return c if s==0 else None
def test(a,b):
    if size(a)<2 or size(b)<2: return
    za,zb=zpart(a),zpart(b)
    if za is None or zb is None: stats["part undecided"]+=1; return
    pr=max(1,za)*max(1,zb)
    if pr>10**17: stats["product over 1e17, skipped"]+=1; return
    g=glue(a,b); saved=z.memo.get(g)
    c,s=(saved,0) if saved is not None else z(g,cap=pr,lim=LIM)
    if c>=pr: stats["holds"]+=1; stats["max nodes"]=max(stats["max nodes"],size(g)); return
    if s==2: stats["undecided"]+=1; print("undecided",a,b,za,zb,c,flush=True); return
    if c==0 and is_exc(g): stats["exceptional zero"]+=1; return
    stats["FAILURE"]+=1; print("FAILURE",a,b,za,zb,c,flush=True)
def dstar(a,b): return join([leaf]*a+[star(b)])        # double star, rooted at a centre
def families():
    F=set()
    for k in range(1,13):
        F|={star(k), plant(star(k),1), plant(star(k),2), join([plant(leaf,1)]*1+[leaf]*k), join([join([leaf]*(k))])}
        F.add(join([join([leaf]*(k-1)+[]) ]) )
    for a in range(0,9):
        for b in range(0,9):
            if a+b+3<=15:
                for L in (0,1,2,3): F.add(plant(D(a,b),L))
            if a+b+2<=13:
                F.add(dstar(a,b)); F.add(plant(dstar(a,b),1))
                F.add(join([leaf]*a+[join([leaf]*b)]))
                F.add(join([join([join([leaf]*a)]+[leaf]*b)]))     # star rooted at a leaf, with extras
    for k in range(2,5):
        for c in range(1,6):
            if k*(c+1)+1<=15:
                s=join([star(c)]*k); F|={s,plant(s,1),join([star(c)]*(k-1)),join([plant(star(c),1)]*(k-1)+[leaf])}
    for n in range(2,15):
        p=leaf
        for _ in range(n-1): p=join([p])
        F.add(p)
        for i in range(1,(n-1)//2+1): F.add(join([plant(leaf,i-1),plant(leaf,n-2-i)]))
    for legs in [(2,2,2),(2,2,2,2),(3,3,3),(2,2,3),(1,2,3),(3,3,3,3),(2,2,2,2,2),(4,4,4),(2,3,4),(5,5)]:
        s=join([plant(leaf,l-1) for l in legs]); F|={s,plant(s,1)}
    return sorted(x for x in F if 2<=size(x)<=16)
small=[t for n in range(2,8) for t in rooted(n)]
def randtree(n):
    # random recursive tree with random bias, as a bracket string
    ch=[[] for _ in range(n)]; bias=rng.choice([0,1,3,-1])
    for v in range(1,n):
        if bias==-1: p=v-1 if rng.random()<0.7 else rng.randrange(v)
        else: p=rng.choices(range(v),[(1+len(ch[u]))**bias for u in range(v)])[0]
        ch[p].append(v)
    def s(v): return join([s(w) for w in ch[v]])
    return s(0)
if mode.startswith("fam"):
    F=families(); print(len(F),"family trees,",len(small),"small trees")
    todo=[(a,b) for a in F for b in small]+[(a,b) for i,a in enumerate(F) for b in F[i:]]
    todo=[(a,b) for a,b in todo if size(a)+size(b)-1<=int(mode[3:])]
    rng.shuffle(todo); print(len(todo),"pairs",flush=True)
    for a,b in todo:
        if time.time()-t0>budget: break
        test(a,b)
else:
    lo,hi=map(int,mode.split("-"))
    while time.time()-t0<budget:
        n=rng.randint(lo,hi); na=rng.choice([rng.randint(2,n-1),(n+1)//2,rng.randint(2,min(8,n-1))])
        test(randtree(na),randtree(n+1-na))
print(dict(stats),"%.0fs"%(time.time()-t0))
