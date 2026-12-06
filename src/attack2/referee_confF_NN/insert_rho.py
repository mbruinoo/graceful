import itertools,sys
from collections import Counter
def Fms(p,q): return Counter([s*v for v in range(2,2*p+1,2) for s in(1,-1)]+[s*v for v in range(1,2*q,2) for s in(1,-1)])
def designs(p,q):
    D=2*(p+q); need=Fms(p,q); out=[]
    rho=[0]*(D+1); used=[False]*(D+2)
    def rec(x,cnt):
        if x>D: out.append(tuple(rho[1:])); return
        for y in range(1,D+1):
            if used[y]: continue
            j=y-x
            if cnt[j]<=0: continue
            cnt[j]-=1; used[y]=True; rho[x]=y
            rec(x+1,cnt)
            cnt[j]+=1; used[y]=False
    rec(1,Counter(need)); return out
MAXD=int(sys.argv[1])
for p in range(0,4):
    for q in range(1,8):
        D=2*(p+q)
        if D>MAXD: continue
        des=designs(p,q)
        res=Counter(); ex={}
        for r in (1,2):
            L=2*r; tgt=Fms(p,q+r)
            for rho in des:
                for m in range(0,D+1):
                    for blk in itertools.permutations(range(L)):
                        new=[]
                        for x in range(1,D+1):
                            y=rho[x-1]; yy=y if y<=m else y+L
                            new.append((x if x<=m else x+L, yy))
                        for i in range(L): new.append((m+1+i,m+1+blk[i]))
                        if Counter(b-a for a,b in new)==tgt:
                            res[r]+=1; ex.setdefault(r,(rho,m,blk))
        print('F(%d,%d): designs %d, successful insertions raising q by r:'%(p,q,len(des)),dict(res),ex.get(1,''),flush=True)
