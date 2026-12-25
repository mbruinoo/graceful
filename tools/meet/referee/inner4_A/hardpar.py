"""Referee A on INNER4: parity-adversarial pairs: nearly all leafed words, a few bare steps (mostly on one side, so outside Theorem U2) next to v, next to the cuts decided by t, and at the ends. hardpar.py N0 N1 COUNT SEED"""
import random,sys
import os
TMAX=int(os.environ.get("TMAX","0"))      # TMAX: t between 28 and TMAX
n0,n1,cnt,seed=map(int,sys.argv[1:5]); g=random.Random(seed); out=0
while out<cnt:
    n=int(n0*(n1/n0)**g.random()); L=n//2+4; top=(L-1)//2-8; t=top-g.randint(0,12) if g.random()<.5 else g.randint(40,top)
    if TMAX: t=min(top,g.randint(28,TMAX))
    v=g.choice([g.randint(0,40),g.randint(1,L-2),t+g.randint(-30,30),int(t*g.uniform(.08,.2))])
    if not 0<=v<L-1: continue
    spots=[p for p in (v,v+t,v-t,t,L-t,2,L-3,v+t//2,v-t//2,L//2) if 0<=p<L]; k=g.randint(3,7); par=g.randint(0,1); b=set()
    for _ in range(k):
        p=g.choice(spots)+g.choice([0]*3+list(range(-24,25)))
        if g.random()<.8: p+=(p-par)%2
        if 0<p<L-1: b.add(p)
    if g.random()<.3 and v: b.add(v)
    ok=False                                   # words of Theorem U2 left out
    for e in (0,1):
        s=m=0
        for i in sorted(b): s=max(0,s+(1 if i%2==e else -1)); m=max(m,s)
        ok|=m<=2
    if ok: continue
    for p in (0,L-1):
        if g.random()<.5: b.add(p)
    if any(p+1 in b and p+2 in b for p in b): continue
    lf=0 if v in b else g.randint(0,1); side=(v%2)^lf; w=['1']*L
    for p in b: w[p]='0'
    w=''.join(w); R=len(w[side::2])+w[1-side::2].count('1')
    if 2*t>R-1: continue
    if g.random()<.5: w=w[::-1]; v=L-1-v
    print(w,v,lf,t); out+=1
