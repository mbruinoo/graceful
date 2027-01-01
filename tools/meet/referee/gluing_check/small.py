import sys,math,collections
from lib import *
z=Z(sys.argv[1]); N=int(sys.argv[2])
# 1. exact Z of every rooted tree; zero exactly at planted failing D(a,b)
zero={}
for n in range(2,N+1):
    bad=[t for t in rooted(n) if z(t)[0]==0]
    for t in bad:
        u=t
        while len(kids(u))==1: u=kids(u)[0]
        if not is_exc(u): print("FAILURE zero outside exceptions",t)
    zero[n]=len(bad)
    print("nodes",n,"rooted trees",len(rooted(n)),"with Z=0",len(bad),flush=True)
# 2. all pairs
pairs=0;below=[];worst={};worst_strict=collections.defaultdict(lambda:(1e300,))
binfail=0
for na in range(2,N):
    for nb in range(na,N+2-na):
        A=rooted(na);B=rooted(nb)
        for i,a in enumerate(A):
            for b in (B[i:] if na==nb else B):
                g=glue(a,b);pairs+=1
                za,zb,zg=z(a)[0],z(b)[0],z(g)[0]
                pr=max(1,za)*max(1,zb); r=zg/pr
                if zg<pr:
                    below.append((a,b,za,zb,zg))
                    if not is_exc(g) or zg: print("FAILURE",a,b,za,zb,zg,flush=True)
                if zg:
                    key=na
                    if r<worst.get(key,(1e300,))[0]: worst[key]=(r,a,b,za,zb,zg)
                    zf=0 if za and zb else 1
                    k2=(na,nb,zf)
                    if r<worst_strict[k2][0]: worst_strict[k2]=(r,a,b,za,zb,zg)
print("pairs",pairs,"below product",len(below),"of which count 0 and exceptional",sum(1 for x in below if x[4]==0 and is_exc(glue(x[0],x[1]))))
print("least ratio glued/product by nodes of the smaller part (glued count nonzero)")
for k in sorted(worst): print(" ",k,worst[k])
print("least ratio by (smaller,larger,a factor is zero), binomial C(m,m_small) alongside")
for k in sorted(worst_strict): print(" ",k,"%.3f"%worst_strict[k][0],math.comb(k[0]+k[1]-2,k[0]-1),worst_strict[k][1:])
