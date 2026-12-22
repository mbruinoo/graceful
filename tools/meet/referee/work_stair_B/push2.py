# R = lam-2 (one less room than section 2 asks): from every inner tree, push right; expected: goal, or a word, or one left-hanging bracket, lam on -2 ~ lam-2.
import sys
from collections import Counter
def run(lam,L):
    R=lam-2; O=lam; b=lambda x: x if 0<=x<lam else O; cnt=Counter()
    def branch(p,g):
        s={O}; ch=True
        while ch:
            ch=False
            for h,x in p.items():
                if h!=g and (b(x) in s)!=(b(x+h) in s): s|={b(x),b(x+h)}; ch=True
        return set(range(lam))-s
    def fin(p):
        p=dict(p)
        while True:
            B=branch(p,lam)
            if 0 in B or lam-1 in B: return 'goal'
            for g in p:
                u=max(branch(p,g))
                if u+g<=lam-1+R and p[g]!=u: assert p[g]<u; p[g]=u; break
            else: break
        left=[g for g in p if p[g]!=max(branch(p,g))]
        if not left: return 'word'
        assert left==[lam] and p[lam]==-2, p
        w=[None]*lam
        for g in p:
            if g!=lam: w[p[g]]=g
        assert w[lam-2] is None and all(w[v] for v in range(lam) if v!=lam-2)
        return 'lam on -2'
    def gen(g,c,p):
        if not g: cnt[fin(p)]+=1; return
        for x in range(-L,lam+R-g):
            A,B=c[b(x)],c[b(x+g)]
            if A!=B: p[g]=x; gen(g-1,[A if y==B else y for y in c],p); del p[g]
    gen(lam,list(range(lam+1)),{}); return dict(cnt)
for lam in range(3,int(sys.argv[1])+1):
    for L in (1,2,3): print('lam',lam,'L',L,'R',lam-2,run(lam,L),flush=True)
