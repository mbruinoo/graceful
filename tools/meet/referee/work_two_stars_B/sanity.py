"""Reader B, two stars: checks of bookkeeping claims (the proof does not rest on them). Run: python3 sanity.py"""
from fractions import Fraction as Q
from itertools import combinations
import random
random.seed(1)
# 1 strip: b, h by brute force against the formulas; sum h = sum b
for M,w,z0 in ((2000,90,9),(2002,91,12)):
    c={}; h=[0]*(M+1)
    for x in range(1,M):
        for y in range(max(1,M-x-w+1),min(M-1,M-x+w-1)+1):
            if x!=y and M-abs(x-y)>z0:
                h[x]+=1
                if x<y: c[y-x]=c.get(y-x,0)+1
    eb=max(abs(c.get(l,0)-(min(M-l,w) if M-l>z0 else 0)) for l in range(1,M))
    eh=0;mat=0
    for x in range(1,M):
        t=min(x,M-x); f=w+min(t,w)-max(0,z0-t); eh=max(eh,abs(h[x]-f))
        mat=max(mat,abs(h[x]-(w+c.get(M-t,0))))
    print("strip",M,w,z0,"max |b-formula|*w",eb,"max |2h-formula|*w",eh,"max |2h-(1+b)|*w",mat,"sums equal",sum(h)==2*sum(c.values()), "max b*w<=w",max(c.values())<=w)
# 2 same fold pair, at most one number: P(joint) >= product
def claim():
    for cc in [Q(i,10) for i in range(10)]:
        for xi in [Q(i,10) for i in range(1,10)]:
            out=[(1-xi,set()),(xi*(1-cc),{'Np','Nq','Lp','Lq'}),(xi*cc/2,{'Np','Lp'}),(xi*cc/2,{'Nq','Lp'})]
            P=lambda s:sum(p for p,a in out if set(s)<=a)
            for r in (1,2,3):
                for s in combinations(['Np','Nq','Lp','Lq'],r):
                    if {'Np','Nq'}<=set(s): continue
                    q=1
                    for e in s:q*=P([e])
                    if P(s)<q: return s,cc,xi
    return "no failure"
print("joint >= product:",claim())
# 3 coincidences: number of terms with two elements in one fold pair
M=2000; same=lambda a,b:a==b or a+b==M
def cnt(terms): return sum(any(same(p,q) for p,q in combinations(t,2)) for t in terms)
mF=mH=0; bad=[]
for _ in range(300):
    g,g2=random.sample(range(M//4,3*M//4),2); x=random.choice([i for i in (random.randrange(1,M),M-g,g2+1) if i not in(g,g2)])
    mF=max(mF,cnt([(y,abs(x-y),abs(y-g),abs(y-g2)) for y in range(1,M) if y not in(x,g,g2)]))
    l=random.randrange(1,M)
    f=lambda l:cnt([(x,y,abs(x-g),abs(x-g2)) for x in range(1,M) for y in(x-l,x+l) if 0<y<M and x not in(g,g2)])
    if l not in(g,M-g,g2,M-g2): mH=max(mH,f(l))
    bad.append(min(f(g),f(M-g)))
print("F: at most",mF,"terms; H, l not in {g,M-g}: at most",mH,"; H at l=g or M-g: at least",min(bad))
# 4 repair tests
m1=m2=0; viol=0
for _ in range(400):
    y0,d0,y2,d2=(random.randrange(1,M) for _ in range(4))
    if y0+d0==M: continue
    def go(y0,d0):
        s=1 if y0<=M//2 else -1
        for t in range(1,min(M-d0,M//8)):
            if (t-d0)%2==0: yield t,(M+d0+t)//2,(M-d0+t)//2,y0+s*t
    if (y0+d0)%2==0: m1=max(m1,cnt([(t,y1,a,b,b//2) for t,y1,a,b in go(y0,d0)]))
    if (y2+d2)%2:
        s=1 if y2<=M//2 else -1
        ex={M+d2-y2,M-d2-y2} | {y2-e*(M+d2) for e in(1,-1)}|{y2+e*(M-d2) for e in(1,-1)}|{y2-e*(M-d2) for e in(1,-1)}
        n=0
        cand=[random.randrange(1,M,2) for _ in range(6)]+[e for e in ex if 0<e<M]
        for b in cand:
            v=cnt([(t,y1,a,bb,(b+bb)//2,abs(bb-b)//2) for t,y1,a,bb in go(y2,d2) if bb!=b])
            if b not in ex: m2=max(m2,v)
            elif v>40: viol+=1
print("repair, b even: at most",m1,"; b odd, first b allowed: at most",m2,"; excluded b that are really bad:",viol)
