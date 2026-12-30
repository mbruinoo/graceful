"""Pieces of m copies of 'a node with two leaves' at a centre, mod 8, no repairs.
Centre c is bottom with label 0 (shift); cut roots are top. Each new node/length residue mu times."""
import itertools,time,sys
from collections import Counter
k=8
def solve(a,leaves,q,limit=3*10**6):
    mu=(3*a+sum(leaves))//8
    need=[mu]*8;le=[mu]*8;steps=[0]
    # slots: (parent label source, sign, index for symmetry)
    def rootstep(i,prev):
        steps[0]+=1
        if steps[0]>limit: raise TimeoutError
        if i==a: return leaf(0,[(q[j],n) for j,n in enumerate(leaves)])
        for r in range(8):               # root of branch i, top
            d=r
            if not(need[r] and le[d]):continue
            need[r]-=1;le[d]-=1
            for x in range(8):
                dx=(r-x)%8
                if not(need[x] and le[dx]):continue
                need[x]-=1;le[dx]-=1
                for y in range(x,8):
                    dy=(r-y)%8
                    if not(need[y] and le[dy]) or (r,x,y)<prev:continue
                    need[y]-=1;le[dy]-=1
                    ok=rootstep(i+1,(r,x,y))
                    need[y]+=1;le[dy]+=1
                    if ok:return True
                need[x]+=1;le[dx]+=1
            need[r]+=1;le[d]+=1
        return False
    def leaf(t,groups):
        flat=[g for g,n in groups for _ in range(n)]
        def go(j):
            if j==len(flat):return True
            for x in range(8):
                d=(flat[j]-x)%8
                if need[x] and le[d]:
                    need[x]-=1;le[d]-=1;ok=go(j+1);need[x]+=1;le[d]+=1
                    if ok:return True
            return False
        return go(0)
    return rootstep(0,(-1,-1,-1))
for a,leaves in ((2,(2,)),(2,(1,1)),(5,(1,)),(4,(2,2)),(8,())):
    fail=[];unk=0;t=time.time()
    for q in itertools.product(range(8),repeat=len(leaves)):
        try:
            if not solve(a,leaves,q): fail.append(q);break
        except TimeoutError: unk+=1
        if time.time()-t>40:break
    print("branches",a,"leaves at roots",leaves,"first failing cut numbers:",fail[:1],"undecided",unk,flush=True)
