import sys
from wings2 import match
from itertools import combinations
def scan(m,t,maxsol=2):
    R=3*t+2; zr=(2*t-m+3)//3; mu=lambda r:R+1-r
    X=list(range(m+1,m+t+1)); res=[]
    for w in range(0,t//2+1):
        n=t-2*w; Lz=t+w+1
        if n<1 or (R-n)%2: continue
        lo_p=(R-n)//2+1
        found=0
        for s in range(0,n+2):
            if (n+s)%2==0: continue
            h=(n+s-1)//2
            if s>h+1: continue
            for c0 in range(m,m+t-n+1):
                A=lo_p-2-c0-n; dlo,dhi=A+n+1-h,A+n+1+h
                if dlo<1 or dhi>Lz: continue
                comb=[A+n+2-s+2*j for j in range(s)]
                core=set(range(dlo,dhi+1))-set(comb)
                if zr in core: continue
                rest=sorted(set(range(1,Lz+1))-core-{zr})
                if len(rest)!=3*w: continue
                WX=[x for x in X if not (c0<x<=c0+n)]
                if w>7: continue
                for G in combinations(rest,w):
                    Dw=[r for r in rest if r not in G]
                    sol=match(list(G)+[mu(g) for g in G],WX,Dw)
                    if sol:
                        res.append((w,n,s,h,c0,G,sorted((p,x,p-x) for p,x in sol.items()))); found+=1
                        break
                if found>=maxsol: break
            if found>=maxsol: break
    return res
m=int(sys.argv[1]); t=int(sys.argv[2])
for r in scan(m,t):
    print('w',r[0],'n',r[1],'s',r[2],'h',r[3],'c0',r[4],'G',r[5]); print('   ',r[6])
