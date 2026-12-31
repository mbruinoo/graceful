"""SCALES.md section 2: the scale-invariant law, solved for the leaf shift h and checked by a direct sum over places (not by the formulas)."""
import numpy as np
def mean(f,e,h): x=(np.arange(4000)+.5)/4000*2*e-e; return f(x+h).mean()          # offsets uniform on [h-e,h+e]
for lam in (.3,.1,.03):
    for e in (.02,.05,.1):
        mu=mean(lambda x:1/(1+2*x),e,0);F=lambda h:(1-lam)*mu+lam*mean(lambda x:1/(1+2*x),e,h)-1
        a,b=0,.25
        if F(b)>0: print('leaf share %.2f width %.2f: no shift up to 1/4'%(lam,e));continue
        for _ in range(60):
            c=(a+b)/2
            if F(c)>0: a=c
            else: b=c
        h=a;c=(1-lam)*mu;r=lam*mean(lambda x:1/(1-2*x),e,h)/c
        # direct: places 1..Z, each with inner share 1-lam (ends z(1/2-x), z(1/2+x)), leaf share lam (parent z(1/2-y), leaf z(1/2+y)), both sides equally
        Z=40000;z=np.arange(1,Z+1)[:,None];x=((np.arange(200)+.5)/200*2*e-e)[None,:];lo,hi=.25*Z*.5,.5*Z*.75;L=hi-lo
        cnt=lambda t:((t>lo)&(t<hi)).sum()/200/L
        ends=(1-lam)*(cnt(z*(.5-x))+cnt(z*(.5+x)))/2;inn=ends/2;par=lam*cnt(z*(.5-h-x))/2;leaf=lam*cnt(z*(.5+h+x))/2
        print('leaf share %.2f width %.2f: shift h = %.5f, inner %.5f, leaves per inner node r = %.5f; direct, per side: inner %.4f + leaves %.4f = %.4f, parents/inner %.4f'%(lam,e,h,c,r,inn,leaf,inn+leaf,par/inn))
