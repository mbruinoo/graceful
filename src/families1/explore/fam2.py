import sys
from blocks2 import ok_line
from lastp import C1
def dsteps(ln, v1, v2, L):
    m=len(ln); out=[]
    for g1 in range(m+2):
        for g2 in range(m+2):
            if g1==g2: continue
            nl=list(ln)
            for v,g in sorted([(v1,g1),(v2,g2)],key=lambda z:z[1]): nl.insert(g,v)
            if ok_line(nl,L): out.append(((g1,g2),nl))
    return out
def run(L, U=5):
    h=(L-1)//3; d=(h+1)//2; core=C1(L-2); P1='p%d'%(L-1); PL='p%d'%L; res=[]
    for (gg,base) in dsteps(core,P1,'x',L-1):
        n0=len(base)
        for g in range(1,n0+1):
            for c in range(-6,9):
                ok=True; us=[]
                for u in range(0,U+1):
                    v=u+c
                    if v<0: continue
                    ln=base[:g]+['x']*u+[PL]+['x']*v+base[g:]
                    if not ok_line(ln,L): ok=False; break
                    us.append(u)
                if ok and len(us)>=3: res.append((gg,g,c,1+2*us[0]+c))
    return h,d,res
for L in [int(z) for z in sys.argv[1].split(',')]:
    h,d,res=run(L); print(L,'h',h,'d',d,res)
