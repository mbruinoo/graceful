# check7.py FILE.. [-size S] [-tests T] : separate check of cone certificates "tree with leaf numbers |slots of T | clean set ; clean set ; ..", from the definitions.  Shares no code with the search.
# 1. each row: a tree of the named shape, graceful, v on 0, y comes off alone (y taken out: graceful again).  2. each set: leaves not on v or p, clean by counting.
# 3. z3: for each skeleton no choice of leaf numbers is outside all cones (base + whole multiples >= 0 of what the sets add).  4. T random chains of doublings carried out arc by arc.
import os,sys,itertools,random,z3
from collections import defaultdict
av=sys.argv[1:]; opt={}
for o in ('-size','-tests'):
    if o in av: i=av.index(o); opt[o]=int(av[i+1]); del av[i:i+2]
def read(code):
    par=[];lv=[];st=[];p=None;i=0
    while i<len(code):
        if code[i] in '([':
            par.append(st[-1] if st else None); st.append(len(par)-1); p=len(par)-1 if code[i]=='[' else p; j=i+1
            while code[j].isdigit(): j+=1
            lv.append(int(code[i+1:j] or 0)); i=j
        else: st.pop(); i+=1
    return par,lv,p
def graceful(E): return sorted({q for e in E for q in e})==list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
def off(E,D):
    F=[e for e in E if e[0] not in D and e[1] not in D]; r={q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; return [(r[a],r[b]) for a,b in F]
def clean(E,D):
    own=[abs(a-b) for a,b in E if a in D or b in D]; return all(sum(min(e)<q<max(e) for q in D)==sum(l<abs(e[0]-e[1]) for l in own) for e in E)
def det(M):
    if not M: return 1
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))
def inside(base,G,h):   # Cramer's rule on a square part with determinant not 0; the other rows must agree
    r=len(G); d=len(h)
    for R in itertools.combinations(range(d),r):
        D=det([[G[j][i] for j in range(r)] for i in R])
        if D: break
    else: raise AssertionError('sets not independent')
    s=1 if D>0 else -1; A=abs(D); con=[]; num=[]
    for j in range(r):
        co=[s*(-1)**(j+k)*det([[G[q][i] for q in range(r) if q!=j] for i in R if i!=R[k]]) for k in range(r)]; e=sum(c*(h[R[k]]-base[R[k]]) for k,c in enumerate(co)); num.append(e); con+=[e>=0]+([e%A==0] if A>1 else [])
    return con+[A*(h[i]-base[i])==sum(G[j][i]*num[j] for j in range(r)) for i in range(d) if i not in R]
rows=defaultdict(list); n=0; lines=set()
for f in av:
    for l in open(f):
        code,x,g=l.rstrip('\n').split('|'); code=code.strip(); par,lv,p=read(code); w=x.split(); s=len(par); X=[int(a.split(':')[0]) for a in w[:-1]]; L=[[int(q) for q in a.split(':')[1].split(',') if q] for a in w[:-1]]; y=int(w[-1]); kid=[u in par for u in range(s)]
        k=sum(q==0 for q in par[1:]); assert X[0]==0 and [len(q) for q in L]==lv and p and lv[0]==max(0,3-k) and lv[p]==(0 if kid[p] else 1) and all(lv[u] or kid[u] for u in range(1,s))
        E=[(X[par[u]],X[u]) for u in range(1,s)]+[(X[u],q) for u in range(s) for q in L[u]]+[(X[p],y)]; assert graceful(E) and graceful(off(E,{y})),l
        who={q:u for u in range(s) for q in L[u]}; fr=[u for u in range(1,s) if u!=p]; S=[]; G=[]
        for t in g.split(';'):
            if t.strip(): D=set(map(int,t.split(','))); assert len(D)==len(t.split(',')) and all(who[q] in fr for q in D) and clean(E,D); S.append(D); G.append([sum(who[q]==u for q in D) for u in fr])
        rows[''.join(c for c in code if not c.isdigit())].append((par,p,fr,[lv[u] for u in fr],G,E,y,S)); n+=1; lines.add(x)
def split(Z,h,deep):   # by even / odd leaf numbers, a class that is still too slow again, up to deep times; every class must be held
    for q in itertools.product((0,1),repeat=len(h)):
        Z.push(); hh=[z3.FreshInt() for _ in h]; Z.add([x==2*c+e for x,c,e in zip(h,hh,q)]); c=Z.check()
        if c==z3.unknown and deep>1: c=split(Z,hh,deep-1)
        Z.pop()
        if c!=z3.unsat: return c
    return z3.unsat
good=0; bad=[]
for k,C in sorted(rows.items()):
    par,p,fr=C[0][:3]; s=len(par); kid=[u in par for u in range(s)]; h=[z3.Int(f'h{u}') for u in fr]; Z=z3.Solver(); Z.set('timeout',1000*int(os.environ.get('TO','15'))); Z.add([q>=(0 if kid[u] else 1) for q,u in zip(h,fr)])
    sy=[m for m in ((0,)+q for q in itertools.permutations(range(1,s))) if m[p]==p and all(par[m[u]]==m[par[u]] for u in range(1,s))]
    for _,_,_,b,G,_,_,_ in C:
        for m in sy: Z.add(z3.Not(z3.And([z3.BoolVal(True)]+inside(b,G,[h[fr.index(m[u])] for u in fr]))))
    r=Z.check()
    if r==z3.unknown: r=split(Z,h,3)   # too slow in one piece
    good+=r==z3.unsat
    if r!=z3.unsat: bad.append((k,str(r)))
print('rows',n,'lines',len(lines),'skeletons',len(rows),'settled for all leaf numbers',good,'not',bad[:5])
if '-size' in opt:
    S=set(); s=opt['-size']
    for P in itertools.product(*[range(i) for i in range(1,s)]):
        for p in range(1,s):
            f=lambda u: ('[' if u==p else '(')+''.join(sorted(f(c) for c in range(1,s) if P[c-1]==u))+(']' if u==p else ')')
            S.add(f(0))
    print('all skeletons with',s,'inner nodes:',len(S),'in the files:',len(S&set(rows)),'missing',sorted(S-set(rows))[:40])
R=random.Random(1); big=0
for _ in range(opt.get('-tests',0)):
    par,p,fr,b,G,E,y,S=R.choice(R.choice(list(rows.values()))); E=list(E); D=[tuple(sorted(d)) for d in S]
    for _ in range(R.randint(1,10)):
        if not D: break
        d=R.choice(D); w={q:[a if c==q else c for a,c in E if q in (a,c)][0] for q in d}; new={2*q+(1 if w[q]<q else -1):2*w[q] for q in d}; F=[(2*a,2*c) for a,c in E]+[(c,a) for a,c in new.items()]
        r={q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; E=[(r[a],r[c]) for a,c in F]; assert r[0]==0; y=r[2*y]; D=[tuple(r[2*q] for q in t) for t in D]; assert graceful(E) and graceful(off(E,{y}))
    big=max(big,len(E)+1)
if big: print('doubling carried out',opt['-tests'],'times, 0 wrong, largest tree',big,'nodes')
