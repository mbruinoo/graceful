# hang.py S : rule (b).  Hang a star (new node x with J leaves) on node u of a stored line that has a throat (a gap under every arc).  By Lemma 3 of src/join a star fits when u stands beside the throat (any J)
# or when exactly J slots lie between u and the throat.  Each case is built and checked.  Counts line-places and skeletons reached.
import sys; sys.path[:0]=['src/ready','src/skel']; from settle import *; from aim import parse
s=int(sys.argv[1]); low=stored(s); n=th=ok=ins=0; dep=Counter(); reach=set(); full=set(); allb=set(skeletons(s+1))
def good(E): return sorted({q for e in E for q in e})==list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
for l in low:
    k,a,X,L,y=parse(l); K,p=tree(k); E=[(X[u],X[w]) for u in range(len(K)) for w in K[u]]+[(X[u],q) for u in range(len(K)) for q in L[u]]+[(X[p],y)]; N=len(E)
    lo=max(min(e) for e in E); hi=min(max(e) for e in E); T=lo<hi   # throat between slots lo and lo+1 = hi
    th+=T
    for u,b in ups(k):
        n+=1
        if not T: continue
        g=lo; t=g-X[u] if X[u]<=g else X[u]-g-1; dep[t]+=1
        for J in ([1,2,3] if t==0 else [t]):
            m=J+1; up=lambda q:q+m if q>g else q; F=[(up(c),up(d)) for c,d in E]; block=list(range(g+1,g+1+m)); left=X[u]<=g
            x=(block[-1] if left else block[0]) if t==0 else (block[0] if left else block[-1])
            F+=[(up(X[u]),x)]+[(x,q) for q in block if q!=x]; assert good(F),(l,u,J)
            yy=up(y); D=[(c-(c>yy),d-(d>yy)) for c,d in F if yy not in (c,d)]; keep=good(D); inside=min(X[u],g+.5)<y<max(X[u],g+.5); assert keep==(not inside)      # y still comes off alone exactly when it is not between u and the throat
        if inside: ins+=1; continue
        ok+=1; reach.add(b)
        if t==0: full.add(b)
print(f'{s} -> {s+1}: lines {len(low)}, with a throat {th}; line-places {n}, star can be hung {ok}; spoilt because y stands between',ins,'; depth of the place',dict(sorted(dep.items())[:8]),f'; bigger skeletons reached {len(reach)} of {len(allb)}, at depth 0 {len(full)}'); print('  never:',sorted(allb-reach)[:12])
