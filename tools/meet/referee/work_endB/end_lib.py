# Referee end_B: literal moves on one tree (used by heavywalk.py, forward.py, split.py)
from collections import Counter
def lens(at,pos,A): return [abs(pos[y]-pos[x]) for x in at for y in A[x] if y in pos and pos[y]>pos[x]]
def graceful(at,A):
    p={x:i for i,x in enumerate(at)}; return sorted(lens(at,p,A))==list(range(1,len(at)))
def order_flags(at2,c1,c2,A):           # c1 first, then c2
    h=[x for x in at2 if x!=c2]; m=len(at2)-2; p={x:i for i,x in enumerate(h)}; C=Counter(lens(h,p,A)); q={x:i for i,x in enumerate(at2)}
    dup=[l for l in C if C[l]>1]; mis=[l for l in range(1,m+1) if not C[l]]
    if not dup and not mis: return 'D'
    if len(dup)==1 and C[dup[0]]==2 and len(mis)==1 and max(C)<=m:
        d1=[abs(p[c1]-p[y]) for y in A[c1] if y in p][0]; d2=[abs(q[c2]-q[y]) for y in A[c2] if y in q][0]
        return 'BN' if mis[0]==dup[0]+1 and d1==dup[0] and d2==dup[0]+2 else 'B'
    return ''
def moves(at,A):                        # yields (line, set of classes, new dots)
    m=len(at); S=set(at); fr=[(c,p) for p in at for c in A[p] if c not in S]
    for c,p in fr:
        for g in range(m+1):
            b=at[:g]+(c,)+at[g:]
            if graceful(b,A): yield b,set('TNBAE'),(c,)
    for c,p in fr:
        for d,q in fr:
            if c==d: continue
            for g in range(m+1):
                for h in range(g,m+1):
                    b=at[:g]+(c,)+at[g:h]+(d,)+at[h:]
                    if not graceful(b,A): continue
                    f=order_flags(b,c,d,A)+order_flags(b,d,c,A); s=set('A')
                    if 'D' not in f: s.add('E')
                    if 'B' in f: s.add('B')
                    if 'N' in f: s|=set('NB')
                    yield b,s,(c,d)
