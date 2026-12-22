# strip.py TESTS : the stripping lemma, carried out.  v has one inner neighbour.  Walk from v along nodes with exactly one inner child to the first node w that is p or has two or more inner children.
# A: v, the walk, all their leaves, w at the end = caterpillar, zigzag with v on 0 and w beside the throat.  H: the branch at w, w on slot 0, with y coming off alone.  Glue at w: v on 0, y comes off alone.
# Tests: random walks and leaf numbers glued on random rows of the stored lines (H), and on w = p (H any graceful line with p on 0, y the longest arc).  Then: which skeletons of each size does it cover?
import sys,random; sys.path[:0]=['src/ready','src/skel']; from settle import *; from aim import parse; R=random.Random(4)
def good(E): return sorted({q for e in E for q in e})==list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
def zig(lv):   # caterpillar: spine nodes with lv[i] leaves, then w.  Returns arcs and w's slot; everything alternates between the two ends
    N=sum(lv)+len(lv); lo,hi=0,N; cur=lo; lo+=1; side=0; E=[]
    for m in lv:
        for _ in range(m+1):        # leaves first, the next spine node last
            if side==0: E.append((cur,hi)); nx=hi; hi-=1
            else: E.append((cur,lo)); nx=lo; lo+=1
        cur=nx; side^=1
    return E,cur
def glue(A,w,H):   # H (its root on 0) goes into the throat of A beside w
    lo=max(min(e) for e in A); m=len(H); up=lambda q:q+m if q>lo else q; W=up(w); right=w<=lo      # H grows away from w: to the right if w is left of the throat
    f=lambda q: W+q if right else W-q
    return [(up(a),up(b)) for a,b in A]+[(f(a),f(b)) for a,b in H],f
def off(E,y): D=[(a-(a>y),b-(b>y)) for a,b in E if y not in (a,b)]; return D
low=[l for s in (2,3,4,5) for l in stored(s)]; n=0; big=0; up=0
for _ in range(int(sys.argv[1])):
    lv=[R.randint(2,9)]+[R.randint(0,6) for _ in range(R.randint(0,5))]; A,w=zig(lv); assert good(A) and sum(0 in e for e in A)==lv[0]+1
    k,a,X,L,y=parse(R.choice(low)); K,p=tree(k); H=[(X[u],X[c]) for u in range(len(K)) for c in K[u]]+[(X[u],q) for u in range(len(K)) for q in L[u]]
    t=R.random()
    if t<.35: H.append((X[p],y)); Y=y             # w = root of the row, p deeper
    elif t<.7:   # p on the walk above w: from w on 0 up to p on 0, each new node on a new last slot, turned round, then its leaves; y on the longest arc
        H=off(H+[(X[p],y)],y)
        for _ in range(R.randint(1,4)):
            H.append((0,len(H)+1)); N=len(H); H=[(N-a,N-b) for a,b in H]
            for _ in range(R.randint(0,4)): H.append((0,len(H)+1))
            assert good(H)
        H.append((0,len(H)+1)); Y=len(H); up+=1
    else: H=off(H+[(X[p],y)],y); H.append((0,len(H)+1)); Y=len(H)          # w = p on 0, y on the longest arc
    G,f=glue(A,w,H); assert good(G) and good(off(G,f(Y))) and sum(0 in e for e in G)==lv[0]+1; n+=1; big=max(big,len(G)+1)
print('glued and checked',n,'wrong 0, largest',big,'nodes; p above w in',up)
for s in range(2,9):
    S=skeletons(s); c=Counter()
    for k in S:
        K,p=tree(k)
        if len(K[0])>1: c['v has 2 or more inner neighbours: not covered']+=1; continue
        w=0; met=False
        while len(K[w])==1:
            w=K[w][0]; met|=w==p       # past p we only need the smaller tree to have its root on 0
        n=len(K[w]); t='argued outright (inner nodes form a path from v to p)' if n==0 and w==p else 'needs: root of a smaller tree on 0' if met else 'needs: R for a smaller tree'
        c[t+(', only if the branching node has a leaf' if n==2 else '')]+=1
    print(s,len(S),dict(c))
