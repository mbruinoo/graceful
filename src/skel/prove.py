# prove.py LINES OUTCERT TL SKELETON.. : cones for ALL leaf numbers.  Finds a set of cones (line + independent clean sets) and lets z3 look for leaf numbers in none of them; each one found is
# looked up among the lines, or listed as missing.  Writes the lines used with their clean sets: "code |slots | set ; set ; .." (one cone a row), checked by check7.py, which shares no code.
import sys,re,itertools,time,z3; sys.path[:0]=['src/ready','src/skel']; from aim import *; from skel import mins; from fractions import Fraction; from math import lcm
def solve(G,d):   # forms for the coordinates of t (length d) in the independent vectors G
    k=len(G); M=[[Fraction(G[j][i]) for j in range(k)]+[Fraction(int(i==c)) for c in range(d)] for i in range(d)]; r=0
    for c in range(k):
        q=next((i for i in range(r,d) if M[i][c]),None)
        if q is None: return None
        M[r],M[q]=M[q],M[r]; M[r]=[v/M[r][c] for v in M[r]]
        for i in range(d):
            if i!=r and M[i][c]: M[i]=[a-M[i][c]*b for a,b in zip(M[i],M[r])]
        r+=1
    out=[]
    for i in range(d):
        D=lcm(*[v.denominator for v in M[i][k:]]); out.append(([int(v*D) for v in M[i][k:]],D,i<k))
    return out
def conds(F,base,X):
    c=[]
    for f,D,pos in F:
        s=sum(a*(x-b) for a,x,b in zip(f,X,base)); c+=[s>=0]+([s%D==0] if D>1 else []) if pos else [s==0]
    return c
class Prover:
    def __init__(s,k,rows):
        s.code=k; s.K,s.p=tree(k); s.mn=mins(s.K,s.p); s.fr=[u for u in range(1,len(s.K)) if u!=s.p]; s.A=autos(s.K,s.p); s.L=[]; s.S=None; s.used=[]
        for r in rows:
            f=r.split(' |'); a=list(map(int,f[2].split(',')))
            if a[0]!=s.mn[0] or a[s.p]!=s.mn[s.p]: continue
            V=[(tuple(map(int,t.split(':')[0].split(','))),t.split(':')[1]) for t in f[3].split()]
            for g in s.A:
                inv={w:u for u,w in g.items()}; s.L.append((tuple(a[inv[u]] for u in s.fr),[(tuple(v[inv[u]] for u in s.fr),w) for v,w in V],f[0]+' |'+f[1]))
        s.L.sort(key=lambda t:(-len(t[1]),sum(t[0]))); s.memo={}
    def find(s,h):
        d=len(s.fr); best=None
        for b,V,l in s.L:
            if any(x<y for x,y in zip(h,b)): continue
            for r in range(min(d,len(V)),-1,-1):
                if best and r<=best[0]: break
                for G in itertools.combinations(V,r):
                    F=s.memo.get(tuple(v for v,_ in G))
                    if F is None: F=s.memo[tuple(v for v,_ in G)]=solve([v for v,_ in G],d) or 0
                    if F and all(conds(F,b,h)): best=(r,F,b,l,G); break
                if best and best[0]==r: break
            if best and best[0]==d: break
        return best
    def run(s,TL):   # one solver for each choice of odd and even: x = 2k + r; that keeps z3 quick
        t0=time.time(); n=0; d=len(s.fr)
        if not s.fr: return (True,n,None) if s.L else (False,0,())
        if not hasattr(s,'cls'):
            s.C=[]; s.cls=[]; s.k=[z3.Int(f'k{u}') for u in s.fr]; seen=set()
            for r in itertools.product((0,1),repeat=d):
                im=set()
                for g in s.A:
                    q=[0]*d
                    for i,u in enumerate(s.fr): q[s.fr.index(g[u])]=r[i]
                    im.add(tuple(q))
                if im&seen: continue           # mirror image of a class already in the list
                seen.add(r); Z=z3.Solver(); Z.set('timeout',25000); X=[2*k+q for k,q in zip(s.k,r)]; Z.add([x>=s.mn[u] for x,u in zip(X,s.fr)]); s.cls.append([r,Z,X,0,0])
        for B in (12,24,48,100,None):
            for c in s.cls:
                r,Z,X=c[:3]
                if c[4]==9: continue
                while True:
                    if time.time()-t0>TL: return None,n,None
                    for F,b in s.C[c[3]:]: Z.add(z3.Not(z3.And(*conds(F,b,X))))
                    c[3]=len(s.C); Z.push()
                    if B: Z.add(sum(X)<=B)
                    q=Z.check(); m=Z.model() if q==z3.sat else None; Z.pop()
                    if q==z3.unknown: return None,n,'z3'
                    if q==z3.unsat:
                        if B is None: c[4]=9
                        break
                    h=tuple(2*(m[k].as_long() if m[k] is not None else 1)+q for k,q in zip(s.k,r)); f=s.find(h)
                    if not f: return False,n,h
                    n+=1; s.used.append(f); pos={u:i for i,u in enumerate(s.fr)}
                    for g in s.A:
                        b=[0]*d; G=[[0]*d for _ in f[4]]
                        for u in s.fr:
                            b[pos[g[u]]]=f[2][pos[u]]
                            for q,(v,_) in zip(G,f[4]): q[pos[g[u]]]=v[pos[u]]
                        s.C.append((solve([tuple(q) for q in G],d),b))
        return True,n,None
    def text(s,h):
        a=list(s.mn)
        for u,x in zip(s.fr,h): a[u]=x
        return numbered(s.code,a)
if __name__=='__main__':
    src,out,TL=sys.argv[1:4]; want=sys.argv[4:]; rows={}
    for r in dirs(sorted({' |'.join(l.rstrip('\n').split(' |')[:2]) for f in src.split(',') for l in open(f) if ' |' in l and (not want or re.sub(r'\d','',l.split(' |')[0]) in want)})): rows.setdefault(re.sub(r'\d','',r.split(' |')[0]),[]).append(r)
    done=0
    with open(out,'w') as f:
        for k in want or sorted(rows):
            P=Prover(k,rows.get(k,[])); t0=time.time(); r,n,h=P.run(float(TL)); done+=r is True
            print(k,'ALL leaf numbers' if r else 'open' if r is None else 'missing '+P.text(h),'cones',n,'lines',len({u[3] for u in P.used}),'%.0f s'%(time.time()-t0),flush=True)
            if r:
                for u in dict.fromkeys((u[3],tuple(w for _,w in u[4])) for u in P.used) or [(P.L[0][2],())]: f.write(u[0]+' | '+' ; '.join(u[1])+'\n')
    print('settled',done,'of',len(want or rows))
