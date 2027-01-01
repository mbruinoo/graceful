# Reader B, sections 5.2 to 5.4: one layer in coordinates relative to t, with true lists of about 10^7 places.
# theta=2e-3, w=10^7 (so theta^2 w=40). A few prescribed places and sums are missing. No resting paths.
import numpy as np, random
from math import isqrt,sqrt
def layer(seed,start):
    rnd=random.Random(seed);th=2e-3;w=10**7;W=w*w
    lo,hi=-2*w,5*w
    def lst(a,b,miss): z=np.arange(a,b,dtype=np.int64);return np.setdiff1d(z,np.array(miss),assume_unique=True)
    gx=[rnd.randrange(-w,3*w) for _ in range(2)];gy=[rnd.randrange(-w,3*w)];gz=[rnd.randrange(0,4*w) for _ in range(2)]
    gx=[g for g in gx if g];X=lst(lo,hi,gx);Y=lst(lo,hi,gy);Z=lst(0,2*hi,gz);ey=rnd.choice((-1,0,1));ez=rnd.choice((-1,0,1))
    ib=int(np.searchsorted(X,0))            # rank b: the free place t
    yb=int(np.searchsorted(Y,0))-ey         # y_b: there are b+ey free y below t
    zb=-ez                                  # there are 2b+ez free sums below 2t
    if zb<0: Z=np.concatenate([np.array([-1]),Z]);zb=0
    S=lambda v:int(v.sum())
    a_=lambda w_:int(th*w_/2)
    def moved(i,l,a,D):                     # move the first a tried marks back by D in all
        used=set();tr=X[i-l:i-l+a];new=[];left=D
        free=set(gx)
        for q in range(a):
            c=int(tr[q])-round(left/(a-q))
            if q<a-2:
                while c in used or c in free: c-=1
                used.add(c)
            new.append(c);left-=int(tr[q])-c
        x1,x2=new[-2],new[-1]
        while x1==x2 or x1 in used or x2 in used or x1 in free or x2 in free: x1+=1;x2-=1
        new[-2:]=[x1,x2];assert left==0 and len(set(new))==a and max(new)<int(X[i-l])
        return np.array(sorted(new),dtype=np.int64)
    # Delta at t:  W counts (t-x)+ etc.; relative form  W - l(l-1)-like sums, from the lists themselves
    def Del(Wt,tt,i,jy,kz,l):               # W(t)+[free z between] ... : sum z[2b]-2 sum x[b+l]-2 sum y[b]+sum marks, t-terms cancel
        ny=int(np.searchsorted(Y,tt));nz=int(np.searchsorted(Z,2*tt))
        cx=-2*S(X[i:i+l]-tt)
        cy=-2*S(Y[ny:jy]-tt)+2*S(Y[jy:ny]-tt)
        cz=S(Z[nz:kz]-2*tt)-S(Z[kz:nz]-2*tt)
        return Wt+cx+cy+cz+S(X[i-l:i+l]-tt)
    l=w if start else int((1-th*th)*w)-1
    a=a_(w)
    if start:                               # at b0 the marks are not moved, so (I1) there fixes W(t) for these lists
        W-=Del(W,0,ib,yb,zb,l);assert abs(isqrt(W)-w)<=th*th*w;old=X[ib-l:ib+l]
    else:
        D0=Del(W,0,ib,yb,zb,l);assert abs(D0-2*th*th*w*w)<.45*th*th*w*w,(D0/(th*th*w*w));old=np.concatenate([moved(ib,l,a,D0),X[ib-l+a:ib+l]])
    Q=int(rnd.uniform(2+32*th,2+38*th)*w);t2=int(X[ib+Q])
    W2=W+2*(S(t2-X[ib:ib+Q])+S(t2-Y[yb+ey:int(np.searchsorted(Y,t2))]))+2*t2*ey-2*t2*ez-S(2*t2-Z[zb+ez:int(np.searchsorted(Z,2*t2))])
    w2=isqrt(W2);assert abs(w2-w)<=th*th*w/2
    l2=int((1-th*th)*w2)-1;d=l2-l;assert abs(d)<=3*th*th*w
    D2=Del(W2,t2,ib+Q,yb+Q,zb+2*Q,l2)
    a2=a_(w2);assert 7.0*a2<=D2/a2<=9.3*a2,(D2/a2/a2)
    new=np.concatenate([moved(ib+Q,l2,a2,D2),X[ib+Q-l2+a2:ib+Q+l2]])
    allnew=X[ib+l:ib+Q+l2];assert new[0]>=allnew[0]
    dbl=np.setdiff1d(allnew,new,assume_unique=True);assert len(dbl)==Q-2*l-d
    newY=Y[yb:yb+Q];sums=Z[zb:zb+2*Q];dm,dp=max(-d,0),max(d,0);rest=old
    if dm:                                  # merge
        E=old[(old>.3*w)&(old<.5*w)][:2*dm];ys=[];zs=set();cand=iter(newY[(newY>=1.05*w)&(newY<=1.2*w)])
        for q in range(dm):
            while 1:
                y=int(next(cand));s=(y+int(E[2*q]),y+int(E[2*q+1]))
                if not zs&set(s) and all(s_ not in gz for s_ in s): break
            ys.append(y);zs|=set(s)
        assert all(1.3*w<=s<=1.7*w for s in zs)
        rest=np.setdiff1d(old,E,assume_unique=True);newY=np.setdiff1d(newY,np.array(ys));sums=np.setdiff1d(sums,np.array(sorted(zs)))
    X1=np.sort(np.concatenate([rest,dbl,new[:dp]]));X2=np.setdiff1d(allnew,new[:dp],assume_unique=True);n=Q-dm
    assert len(X1)==len(X2)==len(newY)==n and len(sums)==2*n
    assert S(X1)+S(X2)+2*S(newY)==S(sums)
    R=sqrt(w*(Q-2*w));need=S(X1)+S(newY)-S(sums[:n]);assert abs(need/R**2-1)<=150*th
    i=np.arange(n);err=max(abs(newY-i).max(),abs(sums-np.arange(2*n)).max(),abs(X2-i-w).max());ex=abs(X1-(i-w));big=ex>7*th*th*w
    assert err<=7*th*th*w and big.sum()<=42*th*w and ex.max()<=43*th*w
    B=int(sums[n]);r=int(R/10);low=[x for x in range(int(B-5.5*R)-r//2,int(B-5.5*R)+r//2+5) if x not in gz][:r]
    mean=(need+sum(x for x in low))/r-B;assert 3.8*R<=mean<=5.3*R and B+mean+R<=int(sums[-1])
    lo1=min(int(X1[0]),int(newY[0])-w,int(X2[0])-2*w,int(sums[0])-w,int(B-6*R)-3*w);hi1=max(int(X1[-1]),int(newY[-1])-w,int(X2[-1])-2*w,int(B+mean+R)-w,int(sums[-1])-3*w)
    n1=int(w+8*R)+1;assert -n1<=lo1 and hi1<=n1 and 2*n1+1-n<=16*R+3
    return d,round(need/R**2,3),round(float(err/(th*th*w)),2),int(big.sum())/(th*w),round(float(ex.max()/(th*w)),1),round(mean/R,2)
print("layer: d, total/R^2, error/theta^2w, exceptional entries/(theta w), their error/(theta w), mean above the border/R")
for s in range(2): print("  ",layer(s,s%2))
