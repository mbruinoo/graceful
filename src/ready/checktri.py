# checktri.py : separate check of cert/tri.txt (skeleton (()()[()]), leaf numbers odd, odd, even), from the definitions; shares no code with the search.
# 1. each line graceful, v on 0, y comes off alone; each set named is clean, by counting.  2. a cone = base + whole multiples >= 0 of its directions; z3: no (odd, odd, even >= 2) is outside all cones and their mirror images
import z3,itertools,random
from fractions import Fraction
def graceful(E): return sorted({q for e in E for q in e})==list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
def off(E,D):
    F=[e for e in E if e[0] not in D and e[1] not in D]; r={q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; return [(r[a],r[b]) for a,b in F]
def clean(E,D):
    own=[abs(a-b) for a,b in E if a in D or b in D]; return all(sum(min(e)<q<max(e) for q in D)==sum(l<abs(e[0]-e[1]) for l in own) for e in E)
cones=[];keep=[];n=0
for l in open('src/ready/cert/tri.txt'):
    code,x,g=l.rstrip('\n').split('|'); w=x.split(); X=[int(a.split(':')[0]) for a in w[:-1]]; L=[[int(q) for q in a.split(':')[1].split(',') if q] for a in w[:-1]]; y=int(w[-1])
    assert X[0]==0 and not L[0] and not L[3]      # v, A, B, p, C ; edges v-A v-B v-p p-C
    E=[(X[0],X[1]),(X[0],X[2]),(X[0],X[3]),(X[3],X[4])]+[(X[u],q) for u in (1,2,4) for q in L[u]]+[(X[3],y)]
    assert graceful(E) and graceful(off(E,{y})); base=tuple(len(L[u]) for u in (1,2,4)); assert base[0]%2 and base[1]%2 and base[2]%2==0 and base[2]
    G=[];S=[]
    for r in g.split(';'):
        if not r.strip(): continue
        d=[0,0,0]
        for D in r.strip().split('+'):
            D=tuple(map(int,D.split(','))); assert len(set(D))==len(D) and clean(E,set(D)) and all(any(q in L[u] for u in (1,2,4)) for q in D); S.append(D)
            for i,u in enumerate((1,2,4)): d[i]+=sum(q in L[u] for q in D)
        assert all(q%2==0 for q in d); G.append(tuple(q//2 for q in d))
    cones.append((base,G)); keep.append((E,y,S)); n+=1
h=[z3.Int(f'h{i}') for i in range(3)]; Z=z3.Solver(); Z.add([q>=0 for q in h]); lo=(1,1,2)   # leaf number = lo + 2 h
def solve(G,t):   # whole-number coordinates of t in G, by elimination over the rationals: gives linear forms and side conditions
    k=len(G); M=[[Fraction(G[j][i]) for j in range(k)]+[Fraction(int(i==c)) for c in range(3)] for i in range(3)]; r=0
    for c in range(k):
        q=next(i for i in range(r,3) if M[i][c]!=0); M[r],M[q]=M[q],M[r]; M[r]=[v/M[r][c] for v in M[r]]
        for i in range(3):
            if i!=r and M[i][c]!=0: M[i]=[a-M[i][c]*b for a,b in zip(M[i],M[r])]
        r+=1
    con=[]
    for i in range(3):
        f=M[i][k:]; D=1
        for v in f: D=D*v.denominator//__import__('math').gcd(D,v.denominator)
        s=sum(int(v*D)*u for v,u in zip(f,t)); con+=[s>=0,s%D==0] if i<k and D>1 else [s>=0] if i<k else [s==0]
    return con
for base,G in cones:
    for m in ((0,1,2),(1,0,2)):
        b=[base[i] for i in m]; H=[tuple(g[i] for i in m) for g in G]; Z.add(z3.Not(z3.And(solve(H,[h[i]-(b[i]-lo[i])//2 for i in range(3)]))))
r=Z.check(); print('lines with their directions',n,'; uncovered leaf numbers:','none' if r==z3.unsat else (r,Z.model() if r==z3.sat else ''))
R=random.Random(2); big=0
for _ in range(300):
    E,y,S=R.choice(keep); E=list(E); S=[tuple(s) for s in S]
    for _ in range(R.randint(1,5)):
        if not S: break
        d=R.choice(S); w={q:[a if b==q else b for a,b in E if q in (a,b)][0] for q in d}; F=[(2*a,2*b) for a,b in E]+[(2*w[q],2*q+(1 if w[q]<q else -1)) for q in d]
        r={q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; E=[(r[a],r[b]) for a,b in F]; y=r[2*y]; S=[tuple(r[2*q] for q in s) for s in S]
        assert r[0]==0 and graceful(E) and graceful(off(E,{y}))
    big=max(big,len(E)+1)
print('doubling carried out 300 times, 0 wrong, largest tree',big,'nodes')
