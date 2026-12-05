# selftest.py -- (a) the checker rejects broken labellings; (b) each formula's output for small M is one of the
# solutions listed by the exhaustive search enumstem.py (out/k*m*.txt), an independent cross-check.
import ast,itertools,random
from check import labelling,is_growth
import formulas
random.seed(1)
rej=0;tot=0
for K,F in [(4,formulas.k4_mod3),(5,formulas.k5_mod4)]:
    for M in range(1,8):
        c,st=F(M); f=labelling(K,M,st,c); vs=list(f)
        for _ in range(200):
            a,b=random.sample(vs,2); g=dict(f); g[a],g[b]=g[b],g[a]
            if isinstance(a,tuple) and isinstance(b,tuple) and a[0]==b[0]=='leaf' and a[1]==b[1]: continue  # same tree up to automorphism
            tot+=1; rej+= not is_growth(K,M,g)[0]
print('random label swaps rejected',rej,'of',tot)
for K,F,Ms in [(4,formulas.k4_mod3,range(1,10)),(4,formulas.k4_even,range(2,10,2)),(4,formulas.k4_odd_mod3,range(3,10,2)),(5,formulas.k5_mod4,range(1,5)),(5,formulas.k5_mod4b,range(1,5))]:
    res=[]
    for M in Ms:
        c,st=F(M); key=tuple(sorted(((a,b,tuple(sorted(l))) for a,b,l in st[1:]),reverse=True))
        sols={ast.literal_eval(l) for l in open('out/k%dm%d.txt'%(K,M)) if not l.startswith('#')}
        res.append((M,key in sols))
    # out/k5m1..4 are complete lists (uncapped)
    print(F.__name__,res)
