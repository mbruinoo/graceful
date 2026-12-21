import sys
from blocks2 import ok_line
from lastp import C1
def run(L, K=7):
    core=C1(L-1); n0=len(core); h=(L-1)//3; d=(h+1)//2; pL='p%d'%L; sols=[]
    for g1 in range(1,n0+1):
        for g2 in range(1,n0+1):
            if g1==g2: continue
            for k in range(1,K+1):
                for u in range(0,K+1):
                    for v in range(0,K+1):
                        if (k+u+v)%2==d%2: continue
                        ln=[]
                        for g in range(n0+1):
                            if g==g1: ln+=['x']*k
                            if g==g2: ln+=['x']*u+[pL]+['x']*v
                            if g<n0: ln.append(core[g])
                        if ok_line(ln,L): sols.append((g1,k,g2,u,v))
    return sols
for L in [int(z) for z in sys.argv[1].split(',')]:
    s=run(L); h=(L-1)//3; print(L,'h',h,'d',(h+1)//2,'s',h+2,len(s), s[:20])
