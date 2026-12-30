# every numerical inequality of BOUND.md sections 3-5 at m = 1e7 k^2 ln 16k (worst case q = n/18)
from math import *
def run(k, C=1e7, extra=1.0):
    m = ceil(C*k*k*log(16*k))*extra; n=m+1; q=n/18; r=2*k-2; L=log(16*k)
    gam=exp(-.5)*q/(2*k); s=10/gam; T0=3.3*r+30
    D=sqrt(2*n)*(1+sqrt(L))+sqrt(2*k)
    fail=min(k*k*exp(-q/(8*k*k)),1)+1/(8*k); fail1=4*k*exp(-q/(16*k))+1/(8*k)
    tilt=D/(gam/(4*sqrt(5))/2)
    out_eta=10*r/gam; EQ=3*s*r; ET2=s*r/2
    chi = exp((r/2)*log(T0/r)-(T0-r)/2)
    M1=1-(out_eta+EQ+chi)-ET2/2-.47*EQ
    EF=EQ**.25
    M2=exp(1/6-1/(8*sqrt(s)))+T0/6*exp(-1/(16*sqrt(s)))
    M3=exp((r/2)*log(3)-T0/6)
    rho2=1/(40*pi*pi)
    lnO=(k-1)*log(880*pi*pi)-q*rho2/(88*k)
    O=exp(min(lnO,50))
    ok = fail<1/k and fail1<1/k and tilt<1 and M1>=.99 and EF<=.5 and s*T0<=9/64 and M1-M2-M3-O>0
    return ok, dict(tilt=tilt,M1=M1,M2=M2,M3=M3,O=O,sT0=s*T0,EF=EF,fail=fail*k)
if __name__=="__main__":
    for k in (2,3,8,9,11,100,3000,10**5,10**9,10**15):
        ok,d=run(k); print(k,ok,{a:float('%.3g'%b) for a,b in d.items()}, "edges %.3g"%(1e7*k*k*log(16*k)))
    bad=[k for k in range(2,20001) if not run(k)[0]]
    print("fails k<=20000:",bad[:5])
    print("larger m ok:",all(run(k,extra=10**e)[0] for k in (2,8,9,11,50) for e in range(1,13)))
    print("control C=1e5 ok?",run(8,C=1e5)[0])
    for k in (2,8,9,11,1000):
        lo,hi=1e3,1e7
        for _ in range(60):
            mid=sqrt(lo*hi); lo,hi=(lo,mid) if run(k,C=mid)[0] else (mid,hi)
        print("smallest C that passes, k=",k,"%.3g"%hi)
