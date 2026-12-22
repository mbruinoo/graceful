# the formulas of smt.py on plain numbers against brute.cpp: number of lines at every level, every r
import sys,subprocess
from smt import *
K,a,b,cap=map(int,sys.argv[1:]); O=Num
def lines(L):
    old=[x for x in range(L.m()) if x not in set(L.pos)]; z=[]; x,y,f=1,L.r-1,0       # the zigzag leg written out in full
    while x<=y:
        if f==0: z.append(old[y]); y-=1
        else: z.append(old[x]); x+=1
        f^=1
    assert z[-1]==L.T
    return tuple(sorted(tuple((z if x=='T' else [L.pos[x]])[i] for x in l for i in range(len(z) if x=='T' else 1)) for l in L.legs))
bad=0
for r in range(a,b+1):
    lev=[{} for _ in range(cap+3)]
    def go(L,k,first):
        m=L.m()
        for kind,l1,l2 in moves(L,K):
            if k+kind>cap: continue
            for g1 in range(1,m+1):
                for g2 in (range(1,m+2) if kind==2 else [0]):
                    ok,M=single(O,L,l1,g1) if kind==1 else pair(O,L,l1,l2,g1,g2)
                    if not ok or (first and stays_open(O,L,kind,l1,l2,g1,g2)): continue
                    lev[k+kind].setdefault(lines(M),M)
    for j in range(K):
        go(start(r,(r-j)//2,j),0,True)
    for k in range(1,cap+1):
        for M in list(lev[k].values()): go(M,k,False)
    got=[len(lev[k]) for k in range(1,cap+1)]
    ref=subprocess.run(['/tmp/brute',str(r),str(r),str(cap),str(K)],capture_output=True,text=True).stdout.split()
    ref=list(map(int,ref[5:5+cap]))
    if got!=ref: bad+=1; print('DIFF',r,got,ref)
print('K',K,'r',a,b,'cap',cap,'differences',bad)
