# Full brute force over ALL numberings (no symmetry, leaves as multisets), independent of stars.cpp.
import itertools as it
def run(mods,d1,d2,mid):
    A=list(it.product(*map(range,mods)));k=len(A);I={v:i for i,v in enumerate(A)}
    add=[[I[tuple((x+y)%m for x,y,m in zip(p,q,mods))] for q in A] for p in A]
    n=d1+d2+mid
    def bal(l):
        c=[0]*k
        for v in l:c[v]+=1
        return max(c)-min(c)<=1
    for a in range(k):
     for b in range(k):
      for w in (range(k) if mid else [None]):
        for L in it.combinations_with_replacement(range(k),d1-1):
          N=[a,b]+list(L)+([w] if mid else [])
          if any(N.count(v)>(n+k-1)//k for v in set(N)):continue
          for M in it.combinations_with_replacement(range(k),d2-1):
            if not bal(N+list(M)):continue
            E=[add[a][v] for v in L]+[add[b][v] for v in M]+([add[a][w],add[w][b]] if mid else [add[a][b]])
            if bal(E):return True
    return False
for mods,off in [((2,2),0),((2,2,2),0),((2,2,2),1),((2,2,2),-1),((4,2),0),((3,3),0),((4,2),1),((3,3),1),((8,),0),((8,),1)]:
    k=1
    for m in mods:k*=m
    for mid in (0,1):
        s=k+off-mid
        print(mods,'n=k%+d'%off,'middle' if mid else 'direct','NOT cordial:',[(d,s-d) for d in range(1,s//2+1) if not run(mods,d,s-d,mid)],flush=True)
