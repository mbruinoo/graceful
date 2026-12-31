"""STAGE.md section 2: which errors can one stage not absorb?  Numbers due in the stage: a random set (share u(t), between 0.3 and 1).  Pairs low x - high y with x+y in [s,(1+k)s) and |x-y| <= 2e(x+y).
Quadratic form Q(f) = mean over edges of (f(x)+f(y)+g(x+y))^2, normalised by the degrees; zero modes = errors that cannot be absorbed; gap = next eigenvalue.
Expected before the run: 3 zero modes for inner edges (two counts, one sum), 4 for leaf edges (three counts, one sum), gap not going to 0 with s."""
import numpy as np
e,k=.05,.5;R=np.random.default_rng(1)
for s in (100,200,400,800):
    s2=int(s*(1+k));lo,hi=int((.5-e)*s),int((.5+e)*s2)+1
    def pick():
        t=np.arange(lo,hi);u=np.minimum(1,.3+.7*np.clip((t-lo)/(2*e*s),0,1))*np.where(t>(.5-e)*s2,np.clip(1-(t-(.5-e)*s2)/(2*e*s2),.3,1),1)
        return t[R.random(len(t))<u]
    L,H=pick(),pick();E=[(x,y) for x in L for y in H if s<=x+y<s2 and abs(int(x)-int(y))<=2*e*(x+y)]
    for name in('inner','leaf'):
        # functions: inner: low, high, place;  leaf: parent low, leaf high, parent high, leaf low, place
        off={'l':0,'h':len(L)};n=len(L)+len(H)
        ed=[(0,E)] if name=='inner' else [(0,E),(n,E)];tot=n*len(ed);M=np.zeros((tot+s2-s,)*2);il={x:i for i,x in enumerate(L)};ih={y:len(L)+i for i,y in enumerate(H)}
        for o,Q in ed:
            for x,y in Q:
                v=(o+il[x],o+ih[y],tot+x+y-s)
                for a in v:
                    for b in v: M[a,b]+=1
        d=np.diag(M).copy();ok=d>0;M=M[np.ix_(ok,ok)]/np.sqrt(np.outer(d[ok],d[ok]));w=np.linalg.eigvalsh(M)
        print('s %4d %-5s numbers %d, least options for one element %d: eigenvalues'%(s,name,len(L)+len(H),d[ok].min()),' '.join('%.1e'%q if q<1e-6 else '%.4f'%q for q in np.abs(w[:7])))
