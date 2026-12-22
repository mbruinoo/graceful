# mixed.py COUNT N0 N1 SEED : random attack trees, v of degree exactly 3, no leaf on v, y on a node p (depth 1 to 3 mostly) that is not a leaf of T' and has no spare leaf.
# Arms drawn from: bare leg, comb, hub on a stick, star of stars, even legs of 2, full binary, equal copies.
import sys,random
C,n0,n1,seed=map(int,sys.argv[1:5]); R=random.Random(seed)
def arm(m):
    t=[]           # nested lists, exactly m nodes
    k=R.randrange(7)
    def path(r):
        x=[]
        for _ in range(r-1): x=[x]
        return x
    if m<=2 or k==0: return path(m)
    if k==1:       # comb
        x=[];m-=1
        while m>=2: x=[x,[]];m-=2
        return [x] if m else x
    if k==2:       # hub on a stick
        s=R.randint(0,min(3,m-2)); x=[[] for _ in range(m-1-s)]
        for _ in range(s): x=[x]
        return x
    if k==3:       # stars of size q
        q=R.randint(2,5); x=[];m-=1
        while m>=q+1: x.append([[] for _ in range(q)]);m-=q+1
        if m: x.append(path(m))
        return x
    if k==4:       # legs of 2
        x=[];m-=1
        while m>=2: x.append([[]]);m-=2
        if m: x.append([])
        return x
    if k==5:       # binary
        a=(m-1)//2; return [arm5(a),arm5(m-1-a)]
    a=R.randint(1,m-1) if m>2 else 1     # spine node, then anything
    return [arm(a)]+([arm(m-1-a)] if m-1-a else [])
def arm5(m):
    if m==1: return []
    if m==2: return [[]]
    a=(m-1)//2; return [arm5(a),arm5(m-1-a)]
def enc(t,y): return ('[' if t is y else '(')+''.join(sorted(enc(c,y) for c in t))+(']' if t is y else ')')
seen=set()
while len(seen)<C:
    n=R.randint(n0,n1); e=R.random()
    if e<.25: a=(n-2)//3; A=[a,a,n-2-2*a]
    else:
        a=R.randint(2,6); b=R.randint(2,8) if e<.8 else R.randint(2,(n-2-a)//2+1); A=[a,b,n-2-a-b]
    if min(A)<2: continue
    v=[arm(a) for a in A]
    if e<.1: s=arm(A[0]); import copy; v[0],v[1]=s,copy.deepcopy(s)
    P=[]
    def walk(t,d):
        for c in t:
            if c:
                lf=sum(not q for q in c)
                if lf==0 or (lf==1 and len(c)==1): P.append((c,d+1))
                walk(c,d+1)
    walk(v,0)
    if not P: continue
    near=[c for c,d in P if d<=2]; p=R.choice(near if near and R.random()<.7 else [c for c,_ in P]); y=[];p.append(y)
    s=enc(v,y); assert s.count('[')==1 and len(s)//2==n
    seen.add(s)
print('\n'.join(seen))
