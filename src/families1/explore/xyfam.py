import sys
from blocks2 import ok_line
from lastp import C1
def run(L, E=5):
    core=C1(L-1); n0=len(core); h=(L-1)//3; d=(h+1)//2; PL='p%d'%L
    valid=set()
    for g1 in range(1,n0+1):
        for g2 in range(1,n0+1):
            if g1==g2: continue
            for u in range(E+1):
                for v in range(E+1):
                    for c in range(0,E+1):
                        ln=[]
                        for g in range(n0+1):
                            if g==g1: ln+=['x']*u+[PL]+['x']*v
                            if g==g2: ln+=['y']*c
                            if g<n0: ln.append(core[g])
                        if ok_line(ln,L): valid.add((g1,g2,u,v,c))
    fams=[]
    for (g1,g2,u,v,c) in valid:
        if (u+v)%2==d%2 or c>u+v+1: continue
        for dirn in [(1,0,1),(0,1,1),(1,1,0)]:
            if all((g1,g2,u+i*dirn[0],v+i*dirn[1],c+i*dirn[2]) in valid for i in range(1,3)) and (g1,g2,u-dirn[0],v-dirn[1],c-dirn[2]) not in valid:
                fams.append((g1,g2,u,v,c,dirn))
    return h,d,fams
for L in [int(z) for z in sys.argv[1].split(',')]:
    print(L, run(L)); sys.stdout.flush()
