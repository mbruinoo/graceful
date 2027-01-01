# all pairs with a glued tree of exactly N nodes: is the count at least the product? (count stops at the product)
import sys,time,pickle,os
from lib import *
exe,N,cache,budget=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4])
z=Z(exe); t0=time.time()
if os.path.exists(cache): z.memo=pickle.load(open(cache,"rb"))
def save(): pickle.dump(z.memo,open(cache,"wb"))
for n in range(2,N):
    for i,t in enumerate(rooted(n)):
        if t not in z.memo: z(t)
        if i%2000==0 and time.time()-t0>budget: save(); print("out of time in parts at",n,i); sys.exit(3)
save(); print("parts done",len(z.memo),"%.0fs"%(time.time()-t0),flush=True)
seen={};pairs=0;zeroexc=0;fail=0
for na in range(2,N):
    nb=N+1-na
    if nb<na: break
    A=rooted(na);B=rooted(nb)
    for i,a in enumerate(A):
        for b in (B[i:] if na==nb else B):
            g=glue(a,b);pairs+=1
            pr=max(1,z.memo.get(a,1))*max(1,z.memo.get(b,1))
            if g not in seen or (seen[g][1]==1 and seen[g][0]<pr):
                seen[g]=z(g,cap=pr); z.memo.pop(g,None) if seen[g][1] else None
            c,s=seen[g]
            if c<pr:
                if c==0 and s==0 and is_exc(g): zeroexc+=1
                else: fail+=1; print("FAILURE",a,b,pr,c,s,flush=True)
        if i%200==0 and time.time()-t0>budget: print("out of time at split",na,i,"pairs so far",pairs); sys.exit(3)
print("N",N,"pairs",pairs,"exceptional zero",zeroexc,"failures",fail,"%.0fs"%(time.time()-t0))
