# chkr.py FILE MAXN: separate check of restrict's rows with best = 3: both lines graceful, v on slot 0, right trees, the smaller one is the larger one minus the piece, both universal up to symmetry (static peels)
import sys, itertools
from bad import moves
def ad(E):
    A={}
    for a,b in E: A.setdefault(a,[]).append(b); A.setdefault(b,[]).append(a)
    return A
def enc(A,c,p,m): return ('[' if c==m else '(')+''.join(sorted((enc(A,y,c,m) for y in A[c] if y!=p),reverse=True))+(']' if c==m else ')')
def univ(E):
    if sorted(b-a for a,b in E)!=list(range(1,len(E)+1)): return False
    A=ad(E); r,lf=moves(E); ok={enc(A,0,-1,y) for p in r for y in p}; return all(enc(A,0,-1,y) in ok for y in lf if lf[y])
def star(E): return all(a==0 for a,b in E)
seen=set(); n=bad=0; sys.setrecursionlimit(10000)
rd=lambda s:[tuple(map(int,e.split('-'))) for e in s.split()]
for l in open(sys.argv[1]):
    h,L,z=l.split('|'); f=h.split()
    if int(f[0])>int(sys.argv[2]) or f[4]!='3' or f[2]=='z': continue
    E,F=rd(L),rd(z); n+=1; A=ad(E); T=f[1]; k=int(f[3])
    ok=univ(E) and (univ(F) or star(F)) and enc(A,0,-1,None)==enc(ad(rd(L)),0,-1,None) and len(E)-len(F)==k
    # the piece: some set of k dots of the right kind whose removal gives F
    lf=[y for y in A if len(A[y])==1 and y and A[y][0]]; W=sorted({A[y][0] for y in lf}); G=[[y for y in lf if A[y][0]==w] for w in W]
    if f[2]=='e': C=[[y] for y in lf]
    elif f[2]=='a': C=G
    elif f[2]=='d': C=[lf]
    elif f[2]=='c': C=itertools.product(*G)
    else:
        P={}; o=[0]
        for x in o:
            for y in A[x]:
                if y!=P.get(x): P[y]=x; o.append(y)
        def below(x): return [x]+[z for y in A[x] if y!=P[x] for z in below(y)]
        C=[below(x) for x in A if x and len(A[x])>1]
    def cutb(D): up=lambda s:s-sum(d<s for d in D); return sorted((up(a),up(b)) for a,b in E if a not in D and b not in D)
    ok=ok and any(cutb(set(D))==sorted(F) for D in C if len(D)==k)
    bad+=not ok
print('rows checked',n,'bad',bad)
