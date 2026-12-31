import time,itertools
from lib import *
from b3 import build
S_=S()
# (a) end trees
A=[]
for q in range(30):
 for r in range(30):
  for s in range(30):
   for t in range(60):
    n=1+3*q+3*r+2*s+t
    if n>=4 and alpha(q,r)+T(s)+t<c34(n): A.append((q,r,s,t))
print("(a) fail",len(A),"max q+r+2s+3t",max(q+r+2*s+3*t for q,r,s,t in A),"max n",max(1+3*q+3*r+2*s+t for q,r,s,t in A),"Y in",(0,0,3,0) in A,flush=True)
def sec3val(k,s):
    n,E,f=build(k,s); return size(n,E,f)
low=lambda k,s: math_ceil(23*k/4+3*s/2-1 if k<=s else 11*k/2+7*s/4-1)
from math import ceil as math_ceil
ex={(k,s):sec3val(k,s) for k in range(1,41) for s in range(0,61)}
out=[];De=[];Dl=[]
for k in range(1,41):
  for q in range(80):
    for r in range(80-q):
      if q+r==0: continue
      for s in range(0,41 if k>9 else 60):
        n=1+7*k+3*q+3*r+2*s
        join=5*k+alpha(q,r)+T(s)
        sh=ex.get((k,s),0)+alpha(q,r)
        if k<=9:
            if max(join,sh)<c34(n): De.append((k,q,r,s))
            if max(join,low(k,s)+alpha(q,r))<c34(n): Dl.append((k,q,r,s))
            if q+r+2*s>=52: assert join>=c34(n)
        else:
            assert sh>=c34(n) and low(k,s)+alpha(q,r)>=c34(n),(k,q,r,s)
for name,L in(("exact",De),("lower",Dl)):
    print("(d)",name,len(L),"max n",max(1+7*k+3*q+3*r+2*s for k,q,r,s in L),"max k",max(x[0] for x in L),"max q+r+2s",max(q+r+2*s for k,q,r,s in L),flush=True)
def run(label,items,z):
    bad=[];t0=time.time();done=0
    for p in items:
        if time.time()-t0>150: break
        n,E=endtree(*p)
        ok,b,f=S_.solve(n,E,c34(n),z)
        done+=1
        if not ok: bad.append((p,n,b,c34(n)))
    print(label,done,"of",len(items),"bad",bad[:10],len(bad),round(time.time()-t0),flush=True)
run("(a)",[(0,q,r,s,t) for q,r,s,t in A if (q,r,s,t)!=(0,0,3,0)],-1)
run("(b)",[(2,0,0,0,0),(4,0,0,0,0)],0)
run("(d)",[(k,q,r,s,0) for k,q,r,s in (Dl if len(Dl)>len(De) else De)],0)
