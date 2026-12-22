# check.py SIZE [TESTS] : separate check of cert/sSIZE.txt, from the definitions; shares no code with skel.py.
#  1. every line: a tree of the right shape, graceful, v on 0, y comes off alone.  2. clean sets by counting.  3. z3: the cones cover ALL leaf numbers, for every skeleton
#  listed here afresh.  4. TESTS times: pick random leaf numbers, carry the doubling out arc by arc, check the big line and that y still comes off alone.
import sys,itertools,random,z3
from collections import Counter,defaultdict
size=int(sys.argv[1]); tests=int(sys.argv[2]) if len(sys.argv)>2 else 0
def trees(n):   # parent lists with parent < child, up to isomorphism, with v = 0 and p marked
    S={}
    for P in itertools.product(*[range(i) for i in range(1,n)]):
        for p in range(1,n):
            def f(u): return ('[' if u==p else '(')+''.join(sorted(f(c) for c in range(1,n) if P[c-1]==u))+(']' if u==p else ')')
            S.setdefault(f(0),1)
    return set(S)
def read(code):
    par=[];lv=[];st=[];p=None;i=0
    while i<len(code):
        if code[i] in '([':
            par.append(st[-1] if st else None); st.append(len(par)-1); p=len(par)-1 if code[i]=='[' else p; j=i+1
            while code[j].isdigit(): j+=1
            lv.append(int(code[i+1:j])); i=j
        else: st.pop(); i+=1
    return par,lv,p
def graceful(E): return sorted({q for e in E for q in e})==list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
def off(E,D):   # take the leaves on the slots D away, close up
    F=[e for e in E if e[0] not in D and e[1] not in D]; r={q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; return [(r[a],r[b]) for a,b in F]
def clean(E,D):
    own=[abs(a-b) for a,b in E if a in D or b in D]
    return all(sum(min(e)<q<max(e) for q in D)==sum(l<abs(e[0]-e[1]) for l in own) for e in E)
cert=defaultdict(list); n=0
for l in open(f'src/ready/cert/s{size}.txt'):
    if '|' not in l: continue
    code,x=l.rstrip().split(' |'); par,lv,p=read(code); w=x.split(); X=[int(a.split(':')[0]) for a in w[:-1]]; L=[[int(q) for q in a.split(':')[1].split(',') if q] for a in w[:-1]]; y=int(w[-1])
    assert X[0]==0 and [len(q) for q in L]==lv
    deg0=lv[0]+sum(q==0 for q in par[1:]); assert deg0>=3 and p
    E=[(X[par[u]],X[u]) for u in range(1,size)]+[(X[u],q) for u in range(size) for q in L[u]]+[(X[p],y)]
    assert graceful(E) and graceful(off(E,{y})) and all(lv[u] or u in par for u in range(size))
    who={q:u for u in range(size) for q in L[u]}; D=[]
    for q in who:
        if who[q] not in (0,p) and clean(E,{q}): D.append((q,))
    for q,r in itertools.combinations(who,2):
        if who[q] not in(0,p) and who[r] not in(0,p) and clean(E,{q,r}): D.append((q,r))
    kinds={}
    for d in D: kinds.setdefault(tuple(sorted(who[q] for q in d)),d)
    cert[''.join(c for c in code if not c.isdigit())].append((par,lv,p,E,X,L,y,kinds)); n+=1
def maps(par,p):   # symmetries
    ch=lambda u:[c for c in range(size) if par[c]==u]
    def go(a,b):
        if (a==p)!=(b==p) or len(ch(a))!=len(ch(b)): return
        for o in itertools.permutations(ch(b)):
            for t in itertools.product(*[list(go(c,d)) for c,d in zip(ch(a),o)]):
                m={a:b}
                for q in t: m.update(q)
                yield m
    return list(go(0,0))
good=0; bad=[]
for code in sorted(trees(size)):
    if code not in cert: bad.append(code); continue
    par,_,p=cert[code][0][:3]; kid=[u in par for u in range(size)]; free=[u for u in range(1,size) if u!=p]; least0=max(0,3-sum(q==0 for q in par[1:])); leastp=0 if kid[p] else 1
    X={u:z3.Int(f'n{u}') for u in free}; S=z3.Solver(); S.add([X[u]>=(0 if kid[u] else 1) for u in free])
    for q,lv,_,E,_,_,_,kinds in cert[code]:
        assert lv[0]==least0 and lv[p]==leastp
        ones={k[0] for k in kinds if len(k)==1}; twos={k[0] for k in kinds if len(k)==2 and k[0]==k[1]}; mix=[k for k in kinds if len(k)==2 and k[0]!=k[1]]
        for m in maps(par,p):
            # one matching of mixed pairs at a time, taken greedily from every starting pair; each mixed pair used s times
            for first in range(max(1,len(mix))):
                use=[];seen=set()
                for k in mix[first:]+mix[:first]:
                    if not seen&set(k): use.append(k); seen|=set(k)
                con=[]
                for u in free:
                    if u in seen: continue
                    d=X[m[u]]-lv[u]; con+= [d>=0] if u in ones else [d>=0,d%2==0] if u in twos else [d==0]
                for a,b in use:
                    d,e=X[m[a]]-lv[a],X[m[b]]-lv[b]; s=[]
                    st=lambda u,t: t>=0 if u in ones else z3.And(t>=0,t%2==0) if u in twos else t==0
                    # s copies of the mixed pair; s = 0, 1, d or e is enough to try
                    con.append(z3.Or(*[z3.And(k>=0,st(a,d-k),st(b,e-k)) for k in (z3.IntVal(0),z3.IntVal(1),d,e)]))
                S.add(z3.Not(z3.And(con) if con else z3.BoolVal(True)))
    r=S.check() if free else z3.unsat
    if r==z3.unsat: good+=1
    else: bad.append(code)
print('size',size,'lines',n,'skeletons settled',good,'of',len(trees(size)),'not settled',bad[:9])
R=random.Random(1); allc=[c for v in cert.values() for c in v]; big=0
for _ in range(tests):
    par,lv,p,E,X,L,y,kinds=R.choice(allc); E=list(E); D=dict(kinds); Y=y
    for _ in range(R.randint(1,12)):
        if not D: break
        k=R.choice(sorted(D)); d=D[k]
        # double d: a copy beside every leaf, on the side away from its node
        w={q:[a if b==q else b for a,b in E if q in (a,b)][0] for q in d}; key=lambda q: 2*q
        new={2*q+(1 if w[q]<q else -1):2*w[q] for q in d}; F=[(2*a,2*b) for a,b in E]+[(b,a) for a,b in new.items()]
        r={q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; E=[(r[a],r[b]) for a,b in F]; assert r[0]==0; Y=r[2*Y]; D={k:tuple(r[2*q] for q in v) for k,v in D.items()}
        assert graceful(E) and graceful(off(E,{Y}))
    big=max(big,len(E)+1)
if tests: print('doubling carried out',tests,'times, 0 wrong, largest tree',big,'nodes')
