"""Random towers of Theorem J from full seeds, and trees of Corollary V on them, built and checked from the definition."""
import random
from lib import *
r=random.Random(int(sys.argv[1]));R=rooted(9);W=wits()
class Fu:
    def __init__(s,far,near,sumh,line): s.far,s.near,s.sumh,s.line,s.n=far,near,sumh,line,far+near;s.h=mix((7+sumh)&U)
def seed(t): return Fu(t.far,t.near,sum(mix(c.h) for c in t.ch),lambda s:W[t.h,s])
def J(X,C):
    def line(s):                              # first line of the rule for s<far(X), second for the rest
        if s<X.far: d=X.far-1-s;return put(io(X.line(d)),C.line(d))
        d=s-C.near;return put(io(C.line(d)),X.line(d),'C')
    return Fu(X.far+C.near,X.near+C.far,X.sumh+mix(C.h),line)
sd=[seed(t) for n in R for t in R[n] if all((t.h,s) in W for s in range(t.far))]
c=b=0;big=0;cv=cb=0;cl=[0,0];cbig=0;kmax=0
for rep in range(12):
    pool=r.sample(sd,40)+[x for x in sd if x.n<3]
    for _ in range(4000):
        X,C=r.choice(pool[-25:]),r.choice(pool[-25:])
        if C.near<=X.far<=C.far and X.n+C.n<=900: pool.append(J(X,C))
        if len(pool)>160: break
    tw=pool[42:]
    for T_ in r.sample(tw,min(4,len(tw)))+[max(tw,key=lambda x:x.n)]:
        big=max(big,T_.n);ss=range(T_.far) if T_.far<40 else r.sample(range(T_.far),38)+[0,T_.far-1]
        for s in ss: c+=1;e=bad(T_.line(s),T_.h,s);b+=bool(e);e and print('WRONG J',e)
    for _ in range(25):
        L=(1,1,0,[]);t=0;sm=0;k=0
        for i in range(r.randint(1,9)):
            Q=[x for x in r.sample(pool,30)+r.sample(sd,30) if x.far>t]
            if not Q: break
            C=r.choice(Q);L=put(L,C.line(t));sm+=mix(C.h);t+=C.near;k+=1
        Q=[x for x in pool+sd if x.far<=t and x.near<=t<x.n];kind=0
        if Q and r.random()<.6:                                 # last branch read from the other end: no gap left
            C=r.choice(Q);u=C.line(C.n-1-t);u=u if u[2]<u[1] else flip(u)      # root now left, t places from the right end
            N,g,v,E=L;L=(N+C.n,g,0,[(i,j+C.n) if i<g<=j else None for i,j in E]+[(i+g,j+g) for i,j in u[3]]+[(0,g+u[2])]);sm+=mix(C.h);kind=1;k+=1
        cv+=1;cl[kind]+=1;cbig=max(cbig,L[0]);kmax=max(kmax,k);e=bad(L,mix((7+sm)&U),0,throat=not kind);cb+=bool(e);e and print('WRONG V',e)
print('Theorem J: lines',c,'wrong',b,'largest',big,'| Corollary V: trees',cv,'wrong',cb,'[last with gap, last turned]',cl,'largest',cbig,'most branches',kmax)
