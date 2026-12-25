# as kappa.py, but L4 may use any point r1 of the path (worst path between its bounds) and either side of the last step of M2; exact worst case over o1.
import sys
def run(k,N=250,mu=.26):
    worst=9;arg=None
    for i in range(1,N):
        b=.67*i/N; h=1-b
        for j in range(1,N):
            a=.67*j/N
            if a>2*b+k or a<b/2-k or a+b>1+k or a-k>=mu*3*h or a+mu*3+k<=1: continue
            m2=3*(mu*3*h-a+k)
            if m2<=1-a-k and mu*m2+a+k<=h: continue
            r0=1-a-k-(3*mu*h-a+k); o0=3*mu*h-a+k
            if o0<r0/2: continue
            H0=max((a-k)/mu-h,(1-a-k)/mu-1-2*b)
            if H0>o0+2*(h-r0): continue
            best=-9
            for q in range(0,60):
                r1=a+k+(h-a-k)*q/60; lo=max(r1/2,H0-2*(h-r1)); hi=min(2*r1,o0+2*max(0,r1-r0)) if r1>=r0 else min(2*r1,o0-(r0-r1)/2)
                if lo>hi: best=9;break
                w=9
                for o1 in (lo,(lo+hi)/2,hi):
                    m3=(h-r1)+min(2*(h-r1),9); Hl=max(H0,o1+(h-r1)/2)
                    w=min(w,min(a-k-mu*(r1+o1),1-a-o1-k,max(min(r1-k-mu*m3,Hl-o1-r1-k),min(o1-k-mu*m3,h-r1-o1-k))))
                best=max(best,w)
            if best<worst: worst,arg=best,(round(a,3),round(b,3))
    return worst,arg
for k in map(float,sys.argv[1:]): print(k,run(k))
