# bad.py < "tree\n line..." (fam SHOW output): every universal line, every last move back, and which leaf-bearing dots of the smaller line are left unserved (static peels, symmetry of twins only)
import sys, itertools
def cut(E,D):
    up=lambda s:s-sum(d<s for d in D)
    F=[(up(a),up(b)) for a,b in E if a not in D and b not in D]; n=len(F)
    return F if sorted(b-a for a,b in F)==list(range(1,n+1)) else None
def leaves(E):
    A={}
    for a,b in E: A.setdefault(a,[]).append(b); A.setdefault(b,[]).append(a)
    return {y:A[y][0] for y in A if len(A[y])==1 and y},A
def moves(E):
    lf,A=leaves(E); one=[y for y in lf if cut(E,[y])]; r=[(y,) for y in one]
    r+=[p for p in itertools.combinations(sorted(lf),2) if p[0] not in one and p[1] not in one and cut(E,p)]
    return r,lf
def unserved(E):
    r,lf=moves(E); ok={lf[y] for p in r for y in p}; return sorted({w for w in lf.values() if w and w not in ok})
if __name__ != "__main__": sys.stdin = []
t=''
for l in sys.stdin:
    if l[0]=='(': print(l.split()[0]); continue
    E=[tuple(map(int,e.split('-'))) for e in l.split()]
    if not E: continue
    print('  line',l.strip(),'| unserved',unserved(E))
    r,lf=moves(E)
    for p in r:
        F=cut(E,p); u=unserved(F); L2,A2=leaves(F); print('    back by leaves on',p,'of dots',[lf[y] for y in p],'->', 'par-universal' if not u else 'no leaf comes off for dot %s (with %s leaves)'%(u,[sum(1 for y in L2 if L2[y]==w) for w in u]))
