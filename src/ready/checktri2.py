# checktri2.py [write] : the other parities of (()()[()]).  'write' keeps from out/skel5.txt the lines needed into cert/tri_other.txt; without it, checks them from the definitions (functions of check.py's kind, clean sets of 1 or 2 leaves).
import sys,re,itertools,z3
W='src/ready/cert/tri_other.txt'
def graceful(E): return sorted({q for e in E for q in e})==list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
def off(E,D):
    F=[e for e in E if e[0] not in D and e[1] not in D]; r={q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; return [(r[a],r[b]) for a,b in F]
def clean(E,D):
    own=[abs(a-b) for a,b in E if a in D or b in D]; return all(sum(min(e)<q<max(e) for q in D)==sum(l<abs(e[0]-e[1]) for l in own) for e in E)
def cone(x):
    w=x.split(); X=[int(a.split(':')[0]) for a in w[:-1]]; L=[[int(q) for q in a.split(':')[1].split(',') if q] for a in w[:-1]]; y=int(w[-1]); I=(1,2,4)
    assert X[0]==0 and not L[0] and not L[3]; E=[(X[0],X[1]),(X[0],X[2]),(X[0],X[3]),(X[3],X[4])]+[(X[u],q) for u in I for q in L[u]]+[(X[3],y)]; assert graceful(E) and graceful(off(E,{y}))
    A=[(q,i) for i,u in enumerate(I) for q in L[u]]; G=set()
    for q,i in A:
        if clean(E,{q}): G.add((i,))
    for (q,i),(r,j) in itertools.combinations(A,2):
        if clean(E,{q,r}): G.add((i,j))
    return tuple(len(L[u]) for u in I),sorted(G)
def member(b,G,h):    # leaf numbers h = b + sum of m_g g, one matching: free m (0,1,rest) for one mixed pair, rest by single or double
    out=[]
    for first in [None]+[g for g in G if len(g)==2 and g[0]!=g[1]]:
        d=[h[i]-b[i] for i in range(3)]
        def st(i,t): return t>=0 if (i,) in G else z3.And(t>=0,t%2==0) if (i,i) in G else t==0
        if first is None: out.append(z3.And([st(i,d[i]) for i in range(3)])); continue
        i,j=first; o=3-i-j
        out+=[z3.And(st(o,d[o]),k>=0,st(i,d[i]-k),st(j,d[j]-k)) for k in (z3.IntVal(1),d[i],d[j])]
    return z3.Or(out)
def left(C):
    h=[z3.Int(f'h{i}') for i in range(3)]; Z=z3.Solver(); Z.add([q>=1 for q in h]); Z.add(z3.Not(z3.And(h[0]%2==1,h[1]%2==1,h[2]%2==0)))
    for b,G in C:
        for m in ((0,1,2),(1,0,2)): Z.add(z3.Not(member([b[i] for i in m],{tuple(sorted(m.index(i) for i in g)) for g in G},h)))
    r=Z.check(); return None if r==z3.unsat else [Z.model()[q].as_long() for q in h]
if len(sys.argv)>1:
    P=sorted({l.rstrip().split(' |')[1] for l in open('src/ready/out/skel5.txt') if re.sub(r'\d','',l.split(' |')[0])=='(()()[()])'},key=len); P={x:cone(x) for x in P}; pick=[]
    def has(c,h):
        b,G=c; return any(z3.is_true(z3.simplify(member([b[i] for i in m],{tuple(sorted(m.index(i) for i in g)) for g in G},[z3.IntVal(q) for q in h]))) for m in ((0,1,2),(1,0,2)))
    while True:
        h=left([P[x] for x in pick])
        if h is None: break
        c=[x for x in P if has(P[x],h)]
        if not c: print('not covered',h); sys.exit(1)
        pick.append(max(c,key=lambda x:(len(P[x][1]),-sum(P[x][0]))))
    open(W,'w').write('\n'.join(pick)+'\n'); print('written',len(pick))
else:
    C=[cone(l.rstrip('\n')) for l in open(W)]; print('lines',len(C),'; uncovered leaf numbers of the other parities:',left(C) or 'none')
