"""Referee A, contacts 5.4: at a listed site on c, are 'a is marked as anchor' and 'length a-c is free as a single' independent?
Three listed sites; marks with chance xi; blocks and pair rule as in 5.1 (own code)."""
import numpy as np
rng=np.random.default_rng(1)
H=200000; c=np.array([60,120,300]); lam=np.array([.45,.2,.1]); xi=.05; W=6000
both=anchor=free=0; twice=0; rate=np.zeros(3); R=60
for _ in range(R):
    mA=rng.random(H)<xi; lab=~mA; lab[rng.random(H)<xi]=False; ln=rng.random(H)>xi     # anchor mark; number free; length free
    u=rng.random(H//W+1); usedL=np.zeros(H,int); usedD=np.zeros(H,int); start=0
    for i in range(3):
        y=np.arange(c[i],H); y=y[(y//W)==((y-c[i])//W)]
        t=lab[y]&ln[y-c[i]]&(u[y//W]>=start)&(u[y//W]<start+lam[i]/(1-xi)**3); start+=1.25*lam[i]
        usedL[y[t]]+=1; usedD[y[t]-c[i]]+=1; rate[i]+=t.sum()/H
    twice+=(usedL>1).sum()+(usedD>1).sum()
    a=np.arange(c[0],H); single=ln&(usedD==0)
    both+=(mA[a]&single[a-c[0]]).mean(); anchor+=mA[a].mean(); free+=single[a-c[0]].mean()
both/=R; anchor/=R; free/=R
print('entries given twice:',twice,'; authorised per site',(rate/R).round(3),'wanted',lam)
print('anchor marked %.4f, length free as single %.4f, both %.5f, product %.5f, ratio %.2f'%(anchor,free,both,anchor*free,both/(anchor*free)))
