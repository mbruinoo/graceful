# cert.py FILE R alphabet OUT : picks few cones and has z3 show that they leave out NO leaf numbers. s = t = 0 only.
# Every cone is cut down to independent directions so that membership is a set of linear conditions and divisibilities. Prints holes if there are any.
import sys,itertools,z3,time
from fractions import Fraction as Fr
from math import gcd
from multiprocessing import Pool
import os
NH=int(os.environ.get("NH","5"))
def load(fn):
    D={}
    for l in sorted({l for f in fn.split(",") for l in open(f) if l.startswith("C ")}):
        h,b,v,line=[x.strip() for x in l[2:].split('|')]
        p,s,t=h.split(); p=tuple(99 if x=='m' else int(x) for x in p.split(',')); bb=list(map(int,b.split()))
        st=[]
        for i,a in enumerate(p):
            st.append(bb[2*i])
            if a==99: st.append(bb[2*i+1]-1)
        D.setdefault(p,[]).append((tuple(st),[tuple(map(int,x.split(','))) for x in v.split()],l.strip()))
    return D
def inv(M):  # adjugate-like: returns (N,d) with N*M = d*I, d>0
    n=len(M);A=[[Fr(x) for x in r]+[Fr(i==j) for j in range(n)] for i,r in enumerate(M)];det=Fr(1)
    for c in range(n):
        q=next((r for r in range(c,n) if A[r][c]!=0),None)
        if q is None:return None
        A[c],A[q]=A[q],A[c];f=A[c][c];A[c]=[x/f for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:g=A[r][c];A[r]=[x-g*y for x,y in zip(A[r],A[c])]
    B=[r[n:] for r in A];d=1
    for r in B:
        for x in r:d=d*x.denominator//gcd(d,x.denominator)
    return [[int(x*d) for x in r] for r in B],d
def indep(vs,limit=12):
    """maximal independent subsets of the directions, small ones first; directions that are sums of others are dropped first"""
    vs=sorted(set(vs),key=lambda v:(sum(v),v)); S=set(vs); keep=[]
    for v in vs:
        if any(tuple(a-b for a,b in zip(v,u)) in S for u in vs if u!=v and all(a>=b for a,b in zip(v,u)) and sum(u)>0): continue
        keep.append(v)
    r=rank(keep);out=[]
    for c in itertools.combinations(keep,r):
        if rank(c)==r: out.append(c)
        if len(out)>=limit: break
    return out
def rank(vs):
    A=[list(map(Fr,v)) for v in vs];r=0
    if not A:return 0
    for c in range(len(A[0])):
        q=next((i for i in range(r,len(A)) if A[i][c]!=0),None)
        if q is None:continue
        A[r],A[q]=A[q],A[r]
        for i in range(r+1,len(A)):
            if A[i][c]!=0:f=A[i][c]/A[r][c];A[i]=[x-f*y for x,y in zip(A[i],A[r])]
        r+=1
    return r
def conds(st,G):
    """list of (coeffs, const, kind, mod): kind '=' : expr = 0, '>' : expr >= 0 and divisible by mod"""
    n=len(st);r=len(G)
    if r==0: return [([int(i==j) for j in range(n)],-st[i],'=',1) for i in range(n)]
    for rows in itertools.combinations(range(n),r):
        N=inv([[g[i] for g in G] for i in rows])
        if N: break
    N,d=N;out=[];lam=[]
    for row in N:
        co=[0]*n
        for x,i in zip(row,rows):co[i]=x
        c=-sum(x*st[i] for x,i in zip(row,rows));lam.append((co,c));out.append((co,c,'>',d))
    for i in range(n):
        if i in rows:continue
        co=[0]*n;c=0
        for g,(cc,k) in zip(G,lam):
            co=[a+g[i]*b for a,b in zip(co,cc)];c+=g[i]*k
        co[i]-=d;c+=d*st[i];out.append((co,c,'=',1))
    return out
def inside(cs,x):
    for co,c,k,d in cs:
        v=sum(a*b for a,b in zip(co,x))+c
        if k=='=' and v or k=='>' and (v<0 or v%d):return False
    return True
def form(cs,X):
    r=[]
    for co,c,k,d in cs:
        e=z3.Sum([a*x for a,x in zip(co,X) if a]+[z3.IntVal(c)])
        r.append(e==0 if k=='=' else e>=0)
        if k=='>' and d>1:r.append(e%d==0)
    return z3.And(*r)
# BAD starts: list of (arms, ((coordinate, least, most), ...)): a ring may not stop right before such a word, and words that start so are not asked for
import os
BAD=eval(os.environ.get('BAD','[]')); LOOK=max([len(b[0]) for b in BAD],default=0)
def wid(p): return len(p)+sum(x==99 for x in p)
def badz(p,X,i):
    """z3 condition: the word p[i:] is a bad start"""
    o=wid(p[:i]);r=[]
    for arms,cs in BAD:
        if p[i:i+len(arms)]==tuple(arms): r.append(z3.And(*[X[o+j]>=lo for j,lo,hi in cs],*[X[o+j]<=hi for j,lo,hi in cs if hi is not None]))
    return z3.Or(*r) if r else z3.BoolVal(False)
def isbad(p,x,i=0):
    o=wid(p[:i])
    return any(p[i:i+len(a)]==tuple(a) and all(x[o+j]>=lo and (hi is None or x[o+j]<=hi) for j,lo,hi in cs) for a,cs in BAD)
MINK=int(os.environ.get('MINK','0'))
def low(p):
    """least leaf numbers asked for: MINK leaves on every spine node that has a real arm (an arm-0 letter has a leaf already)"""
    r=[]
    for a in p:
        r.append(MINK if a>0 else max(0,MINK-1))
        if a==99:r.append(0)
    return r
def solve(a):
    p,C,secs=a # C: list of (index, conds in prefix coordinates)
    hs=[];n=len(p)+sum(x==99 for x in p);X=[z3.Int(f'k{i}') for i in range(n)];S=z3.Solver();S.set('timeout',int(secs*1000));S.add(*[x>=low(p)[i] for i,x in enumerate(X)]);S.add(z3.Not(badz(p,X,0)))
    used=[];t0=time.time();C=sorted(C,key=lambda c:(-c[2],sum(c[3])))
    # full cones first, then on demand
    while True:
        if time.time()-t0>secs:return p,hs or '?',used
        r=S.check()
        if r==z3.unsat:return p,hs or None,used
        if r==z3.unknown:return p,hs or '?',used
        m=S.model();x=[m.eval(v,model_completion=True).as_long() for v in X]
        # walk the hole down: smaller holes are more telling
        h=next((c for c in C if inside(c[1],x) and not isbad(p,x,c[4])),None)
        if h is None:
            hs.append(x);S.add(z3.Or(*[a!=b for a,b in zip(X,x)]))
            if len(hs)>=NH:return p,hs,used
            S.add(z3.Or(*[a<b for a,b in zip(X,x) if b>0])) if len(hs)%2 and any(x) else None
            continue
        used.append(h[0]);S.add(z3.Not(z3.And(form(h[1],X),z3.Not(badz(p,X,h[4])))))
def main():
    fn,R,al,out=sys.argv[1],int(sys.argv[2]),[99 if x=='m' else int(x) for x in sys.argv[3].split(',')],sys.argv[4];secs=float(sys.argv[5]) if len(sys.argv)>5 else 20
    D=load(fn);I=[];byp={}
    for p,L in D.items():
        for st,vs,l in L:
            for G in indep(vs):
                I.append((l,G));byp.setdefault(p,[]).append((len(I)-1,conds(st,G),len(G),st))
    J=[]
    for p in itertools.product(al,repeat=R):
        C=[c for r in range(1,R-LOOK+1) for c in [(i,cs,g+(len(p)-r),st,r) for i,cs,g,st in byp.get(p[:r],[])]];J.append((p,C,secs))
    ok=bad=unk=0;use=set();H=[]
    with Pool(4) as P:
        for p,x,u in P.imap_unordered(solve,J):
            use|=set(u)
            if x is None:ok+=1
            elif x=='?':unk+=1;print('undecided',p,len(u))
            else:
                bad+=1;H+=[(p,y) for y in x]
    L=sorted({I[i][0]+' | '+' '.join(','.join(map(str,g)) for g in I[i][1]) for i in use})
    open(out+'.holes','w').write(''.join('0 '+','.join('m' if a==99 else str(a) for a in p)+' '+' '.join(map(str,y))+'\n' for p,y in H))
    open(out,'w').write('\n'.join(L)+'\n');print(f'patterns {len(J)}: proved {ok}, with a hole {bad}, undecided {unk}; holes listed {len(H)}; cones used {len(L)} of {sum(map(len,D.values()))}')
if __name__=='__main__':main()
