import itertools, sys
from collections import Counter
L=int(sys.argv[1]) if len(sys.argv)>1 else 18
def comps(M,total_cnt,sumv):
    # all (p_1..p_M) with p_i>=1, sum p = total_cnt? we enumerate by DFS over counts, bounded by remaining count
    pass
def gen(L):
    out=[]
    for M in range(1,L):
        for m in range(1,L):
            if M+m>L: continue
            # enumerate positive count vectors with sizes
            def rec(vals,i,remaining):  # returns list of (counts tuple,size,sum)
                if i>vals:
                    yield (),0,0; return
                for c in range(1,remaining-(vals-i)+1):
                    for rest,sz,sm in rec(vals,i+1,remaining-c):
                        yield (c,)+rest,sz+c,sm+c*i
            from functools import lru_cache
            pos={}
            for cs,sz,sm in rec(M,1,L-m):
                pos.setdefault(sm,[]).append((cs,sz))
            for cn,sz2,sm2 in rec(m,1,L-M):
                for cs,sz in pos.get(sm2,[]):
                    if sz+sz2<=L: out.append((cs,cn))
    return out
allX=gen(L)
print("interval-support zero-free sum-zero cases, size<=%d:"%L,len(allX))
def U(cs,cn):
    M=len(cs);m=len(cn)
    if m<3: return False
    p1=cs[0]; p2=cs[1] if M>=2 else 0
    A=sum(j*cn[j-1] for j in range(3,m+1))
    return p1>=2 and (p1-1)+2*(p2-1)>=A+3
c3=[x for x in allX if min(len(x[0]),len(x[1]))>=3]
print("min(M,m)>=3:",len(c3))
hit=[x for x in c3 if U(*x) or U(x[1],x[0])]
print("satisfy Cor U hypotheses (either orientation):",len(hit), "one orientation only:",len([x for x in c3 if U(*x)]))
# cases with M=1 (p2=0) satisfying hypothesis in some orientation, ie. proof step 1 breaks
m1=[x for x in allX if len(x[1])>=3 and len(x[0])==1 and U(*x)]
print("hypothesis holds with M=1 (p2=0), m>=3 :",len(m1), m1[:3])
m1b=[x for x in allX if len(x[0])>=3 and len(x[1])==1 and U(x[1],x[0])]
print("same, mirrored:",len(m1b))
# proof steps
badstep=0
for cs,cn in allX:
    for (c1,c2) in ((cs,cn),(cn,cs)):
        if not U(c1,c2): continue
        M=len(c1);m=len(c2)
        p1=c1[0];p2=c1[1] if M>=2 else 0
        A=sum(j*c2[j-1] for j in range(3,m+1))
        b=min(p2-1,(A+3)//2); a=A+3-2*b
        if not (b>=0 and 0<=a<=p1-1): badstep+=1; continue
        # Z, Y
        Zpos=Counter({1:a,2:b}); Zneg=Counter({1:1,2:1,**{j:c2[j-1] for j in range(3,m+1)}})
        assert sum(k*v for k,v in Zpos.items())==sum(k*v for k,v in Zneg.items())
        Ypos=Counter({i:c1[i-1] for i in range(1,M+1)})-Zpos
        Yneg=Counter({1:c2[0]-1,2:c2[1]-1})
        assert all(Ypos[i]>=1 for i in range(1,M+1))
        assert sum(k*v for k,v in Ypos.items())==sum(k*v for k,v in Yneg.items())
print("hypothesis cases where step 1 gives b<0 or a out of [0,p1-1]:",badstep)
