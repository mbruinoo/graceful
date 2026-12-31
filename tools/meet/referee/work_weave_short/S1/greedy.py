import itertools
from lem10 import *
W=[set(range(len(ST))) for _ in range(3)]; marks=(False,False,True)
ch=True
while ch:
    ch=False
    for p in range(3):
        for i in list(W[p]):
            if any(not any(j in W[(p+1)%3] for j in bits(T[dg,marks[p]][i])) for dg in DIG):
                W[p].remove(i); ch=True
print([len(w) for w in W])
print("W2:",sorted(ST[i] for i in W[2]))
# restrict to reachable
seen={ (ZERO,0)}; todo=[(ZERO,0)]
while todo:
    i,p=todo.pop()
    for dg in DIG:
        for j in bits(T[dg,marks[p]][i]):
            if j in W[(p+1)%3] and (j,(p+1)%3) not in seen: seen.add((j,(p+1)%3)); todo.append((j,(p+1)%3))
print("reachable inside W",[sum(1 for x in seen if x[1]==p) for p in range(3)])
# windows with all 16 demands from single states
DEM=[(lambda m,i=i,v=v:m[i]!=v) for i in range(4) for v in range(3)]+[(lambda m,i=i,j=j:m[i]!=m[j]) for i,j in ((0,1),(0,3),(1,2),(2,3))]
def mk(dg,dem):
    return [sum({1<<ID[ns] for ns,m,_ in step(s,*dg,True) if dem(m)}) for s in ST]
TD={(dg,k):mk(dg,d) for dg in DIG for k,d in enumerate(DEM)}
def run(av):
    good=0; per=[0]*16; tot=0
    for bs in itertools.product(range(3),repeat=3):
      for hs in itertools.product(range(3),repeat=3):
        d=[(av[i],bs[i],hs[i]) for i in range(3)]
        ok=[]
        for k in range(16):
            g=True
            for s in W[0]:
                pre=img(img(1<<s,d[0],False),d[1],False)
                if not any(any(j in W[0] for j in bits(TD[d[2],k][i])) for i in bits(pre)): g=False;break
            ok.append(g)
        for k in range(16): per[k]+=ok[k]
        good+=all(ok)
    return good,per
for av in [(1,1,1),(0,0,0),(2,2,2),(0,1,2)]:
    print("a",av,run(av))

def tops():
    for A in range(4,14):
      for B in range(5,13):
        for H in range(6,12):
          if abs(A-B)<=3 and any(6<=B+H-A+dl<=11 for dl in (-1,0,1)): yield A,B,H
TOPS=list(tops())
def endfail(states):
    layer={1<<s for s in states}
    for j in range(3): layer={img(m,dg,False) for m in layer for dg in DIG}
    f=0
    for m in layer:
        for A,B,H in TOPS:
            n=img(img(m,(A%3,B%3,H%3),False),(A//3%3,B//3%3,H//3%3),False)
            f+=not n>>ID[(B//9,A//9,H//9,0,0,0,0)]&1
    return len(layer),f
print("end from all 72 states of W0 (five free digits): sets,fails",endfail(W[0]))
l5={1<<s for s in W[0]}
g=0
for s in W[0]:
    for A,B,H in TOPS:
        n=img(img(1<<s,(A%3,B%3,H%3),False),(A//3%3,B//3%3,H//3%3),False)
        g+=not n>>ID[(B//9,A//9,H//9,0,0,0,0)]&1
print("only two free digits from a state of W0: cases",len(W[0])*len(TOPS),"fails",g)
# every demand separately, over all 27^3 windows
dist=[0]*17
for win in itertools.product(DIG,repeat=3):
    ok=0
    pres=[img(img(1<<s,win[0],False),win[1],False) for s in W[0]]
    for k in range(16):
        if all(any(j in W[0] for i in bits(p) for j in bits(TD[win[2],k][i])) for p in pres): ok+=1
    dist[ok]+=1
print("windows by number of demands they serve (from single states):",dist)
