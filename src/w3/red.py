# red.py N [leaf] : what is left to check on T with N nodes after Lemma 1 of ../count (free leaves on v and p).  y marked [].
#   deg v = 3, or deg v >= 4 and no leaf on v.   default: p not a leaf of T' and at most one leaf besides y on p.   leaf: p a leaf of T'
import sys; from plant import trees; from functools import lru_cache
n=int(sys.argv[1]); lf=len(sys.argv)>2
def kids(t):
    r=[];d=0;a=1
    for i in range(1,len(t)-1):
        d+=1 if t[i]=='(' else -1
        if d==0: r.append(t[a:i+1]); a=i+1
    return r
@lru_cache(None)
def marks(t):      # all ways to mark one wanted leaf inside t (t not the leaf itself)
    if t=='()': return ()
    c=kids(t); k=c.count('()'); S=set()
    if k and ((len(c)==1) if lf else (len(c)>1 and k<=2)): c2=list(c); c2.remove('()'); S.add('('+''.join(sorted(c2)+['[]'])+')')
    for x in set(c):
        for m in marks(x): c2=list(c); c2.remove(x); S.add('('+''.join(sorted(c2)+[m])+')')
    return tuple(S)
out=[]
for t in trees(n):
    c=kids(t)
    if len(c)<3 or (len(c)>3 and '()' in c): continue
    S=set()
    for x in set(c):
        for m in marks(x): c2=list(c); c2.remove(x); S.add('('+''.join(sorted(c2)+[m])+')')
    out+=S
print('\n'.join(out))
