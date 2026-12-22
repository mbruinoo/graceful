# legsonly.py N : every legs-only (T, v) on N nodes, deg v >= 3 (each leaf not on v sits on a node of degree 2), no spare leaf on v (deg v = 3, or no leaf on v: Lemma 1 of ../count),
# with every kind of tip marked [] as y.   For ../w3/out/w3beam
import sys; from lam import br,forests; from functools import lru_cache
n=int(sys.argv[1])
@lru_cache(None)
def marks(t):
    if t=='()': return ()
    c=[];d=0;a=1
    for i in range(1,len(t)-1):
        d+=1 if t[i]=='(' else -1
        if d==0: c.append(t[a:i+1]); a=i+1
    if c==['()']: return ('([])',)
    S=set()
    for x in set(c):
        for m in marks(x): e=list(c); e.remove(x); S.add('('+''.join(sorted(e)+[m])+')')
    return tuple(S)
out=[]; T=0
for l in range(0,3):                         # leaves on v
    for f in forests(n-1-l,n-1-l):
        if len(f)+l<3 or (l and len(f)+l>3): continue
        T+=1; S=set()
        for x in set(f):
            for m in marks(x): e=list(f); e.remove(x); S.add('('+''.join(sorted(e+['()']*l)+[m])+')')
        out+=S
print('\n'.join(out)); print(n,'nodes: trees',T,'cases',len(out),file=sys.stderr)
