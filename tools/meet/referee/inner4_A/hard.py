"""Referee A on INNER4: adversarial pairs. hard.py N0 N1 COUNT SEED. Words = 2 to 6 stretches, each rich in one side (every second step leafed), all leafed, nearly all leafed, or random; stretch borders near the lengths where the certificate is tight."""
import random,sys
import os
TMAX=int(os.environ.get("TMAX","0"))      # TMAX: t between 28 and TMAX
n0,n1,cnt,seed=map(int,sys.argv[1:5]); g=random.Random(seed)
def stretch(kind,L,pos):
    if kind in (0,1): return ''.join('1' if (pos+i)%2==kind else '0' for i in range(L))
    if kind==2: return '1'*L
    if kind==3:
        p=g.choice([.003,.02,.1]); return ''.join('0' if g.random()<p else '1' for _ in range(L))
    return ''.join(g.choice('01') for _ in range(L))
out=0
while out<cnt:
    n=int(n0*(n1/n0)**g.random()); L=int(n/1.55); k=g.randint(2,6); cuts=sorted(g.random() for _ in range(k-1)); w=''
    for a,b in zip([0]+cuts,cuts+[1]): w+=stretch(g.choice([0,1,0,1,2,3,4]),int((b-a)*L)+1,len(w))
    w=w.replace('000','010')
    while '000' in w: w=w.replace('000','010')
    if g.random()<.3: w=g.choice(['0','00','0111','1'])+w.lstrip('0')
    if g.random()<.3: w=w.rstrip('0')+g.choice(['0','00','1','010'])
    if '000' in w: continue
    N=len(w)+w.count('1')
    if not n0<=N<=n1: continue
    side=g.randint(0,1); pre=[0]
    for i,c in enumerate(w): pre.append(pre[-1]+(1 if (i%2==side or c=='1') else 0))
    R=pre[-1]; m=g.random(); top=(R-1)//2; t=top-g.choice([0,1,2,3,10]) if m<.5 else int(top*g.random()) if m<.9 else g.randint(28,60)
    if TMAX: t=min(top,g.randint(28,TMAX))
    if t<28 or t>top: continue
    x=g.random()
    want=t*g.uniform(.08,.2) if x<.4 else t+g.choice([-20,-3,0,3,20]) if x<.55 else t*1.8*g.random() if x<.85 else g.randint(0,40)
    i=next((i for i in range(len(w)) if pre[i]>=want),None)
    if i is None or i>=len(w)-1: continue
    if i%2==side: lf=0
    elif w[i]=='1': lf=1
    else:
        i+=1
        if i>=len(w)-1: continue
        lf=0
    if g.random()<.5: w=w[::-1]; i=len(w)-1-i
    print(w,i,lf,t); out+=1
