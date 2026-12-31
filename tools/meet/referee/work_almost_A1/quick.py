"""referee A1: first look: support of psi, far law, tails in the middle of the line"""
import json,numpy as np
d=json.load(open('/home/user/graceful/src/blurred/almost_law.json'));Q=d['Q']
psi={};far={};near={}
for e in d['sol']:
    if e[0]=='psi':psi[e[1],e[2]]=e[3]
    elif isinstance(e[1],str):far[e[0],int(e[1][1]),e[2]]=e[3]
    else:near[tuple(e[:4])]=e[4]
ss=sorted({s for k,s in psi});print('psi support',ss[0],ss[-1])
for s in range(36,107):print(s,[psi.get((k,s),0) for k in('I','1','2')],end='; ')
print()
T=np.zeros((2,3,101))
for (k,t,z),x in far.items():T[t,'I12'.index(k),z+50]=x/Q
F=T.sum(1);z=np.arange(-50,51)
print('tri totals',F.sum(1),'F centre',F@z,'F1,F2 centre',T[:,1]@z,T[:,2]@z)
print('max |F0-F1| far',abs(F[0]-F[1]).max());print(np.round(F,3))
# middle: number x with low coordinate X (cells), high coordinate M-X. D = sum over y>x in low role + y<x in high role
def D(X,M,h=400):
    b=(np.arange(-60*h,60*h)+.5)/h   # y' offsets
    # low role : y' with X+y'<M
    yp=X+b; g=(X+yp<M); 
    def f(x,yp):
        i=np.floor(x);j=np.floor(yp);t=((x-i)+(yp-j)>=1).astype(int);zz=(i-j).astype(int);ok=abs(zz)<=50
        return np.where(ok,F[t,np.clip(zz,-50,50)+50],0)
    A=(f(X*np.ones_like(yp),yp)*g).sum()/h
    Yp=M-X; xx=Yp+b; B=(f(xx,Yp*np.ones_like(xx))*(xx+Yp<M)).sum()/h
    return A+B
for fr in(0,.25,.5,.75):
    v=[D(X,1000+fr) for X in 500+np.arange(-60,60,.13)]
    print('N/U frac',fr,'D near the middle: min %.4f max %.4f'%(min(v),max(v)))
