from lem10 import *
# item 1: all reachable sets (phase 0,1 free, 2 marked)
start=(1<<ZERO,0); seen={start}; todo=[start]; behind=set()
while todo:
    m,p=todo.pop()
    for dg in DIG:
        n=img(m,dg,p==2); q=(n,(p+1)%3)
        assert n, "empty"
        if p==2: behind.add(n)
        if q not in seen: seen.add(q); todo.append(q)
st=0
for m,_ in seen:
    for i in bits(m): st|=1<<i
print("states",bin(st).count('1'),"sets",len({m for m,_ in seen}),"set-phase pairs",len(seen),"behind",len(behind))
mins=[]
for m in sorted(behind,key=lambda x:bin(x).count('1')):
    if not any(x&m==x for x in mins): mins.append(m)
print("minimal",len(mins),"sizes",sorted({bin(x).count('1') for x in mins}))
def has(m): return any(x&m==x for x in mins)
assert all(has(m) for m in behind)
print("initial contains one:",has(1<<ZERO))
# closed under a marked digit and under free digits followed by marked
bad=[(x,dg) for x in mins for dg in DIG if not has(img(x,dg,True))]
print("minimal closed under marked digit:",not bad)
# item 2: five free digits from each minimal set, top digits from ranges
layer=set(mins)
for j in range(3):
    layer={img(m,dg,False) for m in layer for dg in DIG}
    print(" after free",j+1,len(layer),"all contain:",all(has(m) for m in layer))
tops=[]
for A in range(4,14):
  for B in range(5,13):
    for H in range(6,12):
      if abs(A-B)<=3 and any(6<=B+H-A+dl<=11 for dl in (-1,0,1)): tops.append((A,B,H))
cnt=fail=0
for m in layer:
    for A,B,H in tops:
        n=img(img(m,(A%3,B%3,H%3),False),(A//3%3,B//3%3,H//3%3),False)
        goal=ID[(B//9,A//9,H//9,0,0,0,0)]
        cnt+=1
        if not n>>goal&1: fail+=1
print("tops",len(tops),"end cases",cnt,"fail",fail)
# from the minimal sets directly, two free digits (writer's form)
f2=sum(not img(img(x,(A%3,B%3,H%3),False),(A//3%3,B//3%3,H//3%3),False)>>ID[(B//9,A//9,H//9,0,0,0,0)]&1 for x in mins for A,B,H in tops)
print("from minimal, two digits: cases",len(mins)*len(tops),"fail",f2)
# item 3: windows
def mk(dg,dem):
    tab=[0]*len(ST)
    for i,s in enumerate(ST):
        for ns,mk_,_ in step(s,*dg,True):
            if dem(mk_): tab[i]|=1<<ID[ns]
    return tab
DEM=[(lambda m,i=i,v=v:m[i]!=v) for i in range(4) for v in range(3)]+[(lambda m,i=i,j=j:m[i]!=m[j]) for i,j in ((0,1),(0,3),(1,2),(2,3))]
TD={(dg,k):mk(dg,d) for dg in DIG for k,d in enumerate(DEM)}
def imgd(m,dg,k):
    r=0; tab=TD[dg,k]
    for i in bits(m): r|=tab[i]
    return r
for av in [(1,1,1),(0,0,0),(2,2,2)]:
    good=[]
    for bs in itertools.product(range(3),repeat=3):
      for hs in itertools.product(range(3),repeat=3):
        d=[(av[i],bs[i],hs[i]) for i in range(3)]
        pre={img(img(x,d[0],False),d[1],False) for x in mins}
        if all(has(imgd(m,d[2],k)) for k in range(len(DEM)) for m in pre): good.append((bs,hs))
    print("a",av,"good windows",len(good),good[:2])
# greedy (no look-ahead) region: single states from which every digit has a choice staying inside
for label,marks in (("free,free,marked",(False,False,True)),):
    W=[set(range(len(ST))) for _ in range(3)]
    ch=True
    while ch:
        ch=False
        for p in range(3):
            for i in list(W[p]):
                if any(not any(j in W[(p+1)%3] for j in bits(T[dg,marks[p]][i])) for dg in DIG):
                    W[p].remove(i); ch=True
    print("greedy region sizes",[len(x) for x in W],"initial in:",ZERO in W[0])

print("--- diagnose")
import collections
av=(1,1,1)
per=collections.Counter(); best=None
for bs in itertools.product(range(3),repeat=3):
  for hs in itertools.product(range(3),repeat=3):
    d=[(av[i],bs[i],hs[i]) for i in range(3)]
    pre={img(img(x,d[0],False),d[1],False) for x in mins}
    ok=[k for k in range(len(DEM)) if all(has(imgd(m,d[2],k)) for m in pre)]
    for k in ok: per[k]+=1
    if best is None or len(ok)>best[0]: best=(len(ok),bs,hs,ok)
print("per demand",[per[k] for k in range(16)],"best",best)
# weaker reading: after the demanded digit the run can still be completed from every set

print("--- size split")
two=[m for m in mins if bin(m).count('1')==2]
print("size2",len(two),"size3",len(mins)-len(two),"behind sets containing no size-2:",sum(not any(x&m==x for x in two) for m in behind))
M54=two
def has2(m): return any(x&m==x for x in M54)
for av in [(1,1,1)]:
    good=[]
    for bs in itertools.product(range(3),repeat=3):
      for hs in itertools.product(range(3),repeat=3):
        d=[(av[i],bs[i],hs[i]) for i in range(3)]
        pre={img(img(x,d[0],False),d[1],False) for x in M54}
        if all(has2(imgd(m,d[2],k)) for k in range(len(DEM)) for m in pre): good.append((bs,hs))
    print("size-2 family: good windows",len(good),((1,0,0),(1,0,0),(1,2,2)))
    g2=[]
    for bs in itertools.product(range(3),repeat=3):
      for hs in itertools.product(range(3),repeat=3):
        d=[(av[i],bs[i],hs[i]) for i in range(3)]
        pre={img(img(x,d[0],False),d[1],False) for x in mins}
        if all(has(imgd(m,d[2],k)) for k in range(len(DEM)) for m in pre): g2.append((bs,hs))
    print("size-2+3 family",len(g2))

print("--- fail sets")
idx={m:i for i,m in enumerate(mins)}
fails={}
for bs in itertools.product(range(3),repeat=3):
  for hs in itertools.product(range(3),repeat=3):
    d=[(1,bs[i],hs[i]) for i in range(3)]
    f=set()
    for x in mins:
        m=img(img(x,d[0],False),d[1],False)
        if not all(has(imgd(m,d[2],k)) for k in range(len(DEM))): f.add(idx[x])
    fails[bs,hs]=frozenset(f)
sz=sorted(len(f) for f in fails.values())
print("number of failing minimal sets per window: min",sz[0],"43rd",sz[42],"max",sz[-1])
u=set().union(*sorted(fails.values(),key=len)[:43]); print("union over 43 best",len(u))
print("sizes of the failing sets in best windows",sorted({bin(mins[i]).count('1') for i in u}))
# is there a free-digit-only reason
allpre=[{img(img(x,(1,b0,h0),False),(1,b1,h1),False) for x in mins} for b0,h0,b1,h1 in [(0,0,0,0)]]
