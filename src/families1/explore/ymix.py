import sys
from blocks2 import ok_line
from lastp import C1
def run(L, cmax=3, umax=6):
    core=C1(L-1); n0=len(core); h=(L-1)//3; d=(h+1)//2; pL='p%d'%L; sols=[]
    for c in range(1,cmax+1):
        for r in range(1,n0+1):
            for sp in range(1,n0+1):
                if sp==r: continue
                for u in range(0,umax+1):
                    for v in range(0,umax+1):
                        if (u+v)%2==d%2: continue
                        ln=[]
                        for g in range(n0+1):
                            if g==r: ln+=['y']*c
                            if g==sp: ln+=['x']*u+[pL]+['x']*v
                            if g<n0: ln.append(core[g])
                        if ok_line(ln,L): sols.append((c,r,sp,u,v))
    return sols
for L in [int(z) for z in sys.argv[1].split(',')]:
    s=run(L); print(L,(L-1)//3, len(s), s[:12])
