# Theorem 1, sizes only, at the tightest: a part of 50 nodes (and both near 50), t = 3m+47 or 59. No labelling.
import lob,random,time,sys
from th1 import stiff,rword
rng=random.Random(int(sys.argv[1])); t0=time.time(); n=0; A=B=0; mincuts=99; maxbad=0; slack={'Y':99,'M':99,'X':99}
while time.time()-t0<float(sys.argv[2]):
    a=rng.choice([0,1,2,3]); m=a+1
    X=rword(rng,50); Y=rword(rng,rng.choice([rng.randint(120,200),rng.randint(130,330),50+rng.randint(0,80)]))
    if rng.random()<0.5: X,Y=Y,X
    w=X[::-1]+[a]+Y; k=len(X)
    if not lob.classD(w) or stiff(X,3) or stiff(Y,3): continue
    T=lob.Tree(w); cv=T.col[T.sp[k]]; R=T.col.count(cv)
    cnt=lambda i,j,c: sum(1 for u in T.nodes(i,j) if T.col[u]==c)
    t=rng.choice([3*m+47,59,(R-1)//2])
    if not 3*m+47<=t<=(R-1)//2: continue
    if cnt(k+1,len(w),cv)<cnt(0,k,cv): w=w[::-1]; k=len(w)-1-k; T=lob.Tree(w); cv=T.col[T.sp[k]]
    n+=1; O=1-cv; L=len(w)
    delta=cnt(k,L,cv)-1-t; XO=cnt(0,k,O); assert delta>=0 and XO>=17 and cnt(0,k,cv)>=17
    if delta<=XO-1: A+=1; assert lob.nn(w[:k])>=26 and lob.nn(w[k:])>=26; continue
    B+=1; xsz=[cnt(0,k+1,0),cnt(0,k+1,1)]; cuts=0; bad=0
    for e in range(k+2,L):
        if (e-1)&1!=O: continue
        MR=cnt(k+1,e,cv); c=t-MR
        if not m+3<=c<=m+14 or lob.nn(w[e:])<26: continue
        cuts+=1; MO=cnt(k+1,e,O); YR=cnt(e,L,cv); YO=cnt(e,L,O)
        assert e-k-1>=7 and lob.nn(w[k+1:e])>=26 and YR>=20 and YO>=10
        sM=MO-(c+2); sY=YR-2-(2+xsz[O]); sX=xsz[cv]-2-c
        slack={'M':min(slack['M'],sM),'Y':min(slack['Y'],sY),'X':min(slack['X'],sX)}
        assert sM>=0 and sY>=0 and sX>=0,(w,k,t,e)
        good=False
        for d in (1,2):
            P=d+xsz[O]
            if lob.excluded(w[k+1:e],c,True,d,True): continue
            if any(not lob.excluded(w[e:],P,False,o,False) for o in (1,2)): good=True
        bad+=not good
    mincuts=min(mincuts,cuts); maxbad=max(maxbad,bad); assert cuts>=3 and bad<=2
print("requests",n,"tool A",A,"tool B",B,"| least cuts in window",mincuts,"most bad",maxbad,"| least slack",slack)
