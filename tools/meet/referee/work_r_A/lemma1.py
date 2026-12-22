# lemma1.py n : table form of Lemma 1, every (T',v,p) with T' on n-1 nodes: I(T'+leaf on v), I(T'+leaf on p) >= I(T').  Reads t<n>, t<n+1>
import sys
S=sys.argv[2]; n=int(sys.argv[1])
def rd(k): return {l.split()[4]:int(l.split()[1]) for l in open(f'{S}/t{k}')}
A,B=rd(n),rd(n+1)
L='()'
def kids(s):
    r=[];d=0;a=1
    for i in range(1,len(s)-1):
        d+=1 if s[i] in '([' else -1
        if d==0: r.append(s[a:i+1]); a=i+1
    return r
def mk(k): return '('+''.join(sorted(k))+')'
def onp(s):
    k=kids(s)
    if '[]' in k: return mk(k+[L])
    for i,x in enumerate(k):
        if '[' in x: return mk(k[:i]+[onp(x)]+k[i+1:])
c=dv=dp=0; mv=mp=0
for s,I in A.items():
    k=kids(s)
    if '[]' in k: continue          # p = v
    c+=1; V=B[mk(k+[L])]; P=B[onp(s)]
    dv+=V<I; dp+=P<I; mv+=V==I>0; mp+=P==I>0
print(f"T' on {n-1} nodes: cases {c}, drops leaf on v {dv}, leaf on p {dp}; equal and positive {mv}, {mp}")
