"""Every numerical condition of sections 3-6 at W=F*L and above."""
from math import log, sqrt, exp
def check(k,F=5e4):
    L=log(32*k*k); bad=[]
    for W in (F*L,2*F*L,100*F*L):
        D5=sqrt(2.2*W*L); D6=sqrt(3*W*L)
        r={'L>=4.85':L>=4.85,'W>2.4e5':W>2.4e5,
        'D5<=.0067W':D5<=.0067*W,'bern5':D5**2/(2*(W+D5/3))>=L,
        'K5<=.02657W':4*D5+6<=.02657*W,'K5<W/36':4*D5+6<W/36,'s5>0':W/18-D5-1>0,
        'D6<=.0078W':D6<=.0078*W,'bern6(B=2)':D6**2/(2*(4*W/3+2*D6/3))>=L,
        'n1>=W/144':(W/72)/2>=W/144*(1-1e-12),'e1=W/576':(W/72)/8>=W/576*(1-1e-12),
        'n0>=.0374W':.9*(W/24-1/k)>=.0374*W,'e0>=W/5000':(W/24-1/k)/200>=W/5000,
        'W/5000>=10L':W/5000>=10*L*(1-1e-12),'W/576>=10L':W/576>=10*L,
        '2ke^-10L<1/8k':log(2*k)-10*L<-log(8*k),
        's6>0':W/18-D6-7>0,'13<W/144':13<W/144,
        'K0<=.0274W<.0374W':3.5*D6+17.5<=.0274*W<.0374*W}
        bad+=[n for n,v in r.items() if not v]
    return bad
first={}
for k in list(range(2,100001))+[10**e for e in range(6,31)]:
    for n in check(k): first.setdefault(n,k)
print("failing at 5e4 (first k):",first)
for F in (4.9e4,3e4):
    b={}
    for k in (2,3,10,1000):
        for n in check(k,F): b.setdefault(n,k)
    print("control F=%g fails:"%F,b)
for k in (2,9,1000):
    for c in (1,k-1,5000):
        n=144*c*k*log(8*k*k); assert (n/18)/(8*c*k)>=log(8*k*k)*(1-1e-12)
        assert (100*c*k*log(8*k*k)/18)/(8*c*k)<log(8*k*k)
print("patterns: 144 passes, 100 fails")
for k in (2,8,9,11,100):
    print(k,"short %.4g"%(5e4*k*log(32*k*k)),"fourier %.4g"%(1e7*k*k*log(16*k)),"c=k-1 term %.3g"%(144*(k-1)*k*log(8*k*k)))
print("crossover c:",[round(5e4*log(32*k*k)/(144*log(8*k*k)),1) for k in (2,100,10**6,10**30)])
