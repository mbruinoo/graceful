# Big cases for "one block, or one block of L-1 plus one stray label" leg inserts: depth-first with a node budget.
# Orders tried: increasing, then random shuffles.   python3 bsbig.py K N CNT [BUDGET] [SHUFFLES]
import sys,random,time
sys.setrecursionlimit(10000)
K,N,CNT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); BUDGET=int(sys.argv[4]) if len(sys.argv)>4 else 3000; SH=int(sys.argv[5]) if len(sys.argv)>5 else 6
def zz(c): return tuple((c-i//2) if i%2==0 else (i+1)//2 for i in range(c))
def edges(f):
    E=[]
    for l in f:
        prev=0
        for v in l: E.append((min(prev,v),max(prev,v))); prev=v
    return E
def inserts(f,L):
    """yield placements; new labels = block of size b at gap j (after old label j) and, if b=L-1, a stray at gap i."""
    m=sum(len(l) for l in f); M=m+L; E=edges(f)
    shapes=[(j,L,None) for j in range(m+1)] if L>=1 else []
    if L>=2: shapes+=[(j,L-1,i) for j in range(m+1) for i in range(m+1) if i!=j]
    random.shuffle(shapes)
    for j,b,i in shapes:
        def new(v): return v+(b if v>j else 0)+(1 if (i is not None and v>i) else 0)
        used=set(); ok=True
        for a,c in E:
            d=new(c)-new(a)
            if d in used: ok=False; break
            used.add(d)
        if not ok: continue
        need=set(range(1,M+1))-used
        base=j+1+(1 if (i is not None and i<j) else 0); blk=list(range(base,base+b))
        ns=blk+([i+1+(b if i>j else 0)] if i is not None else [])
        out=[]; cnt=[0]
        def rec(path,left,need):
            if out or cnt[0]>4000: return
            cnt[0]+=1
            if not left: out.append(tuple(path[1:])); return
            for v in sorted(left,key=lambda v:-abs(v-path[-1])):
                d=abs(v-path[-1])
                if d in need: rec(path+[v],left-{v},need-{d})
        rec([0],frozenset(ns),need)
        if out: yield tuple(tuple(new(v) for v in l) for l in f)+(out[0],)
def build(legs):
    nodes=[0]
    def rec(f,i):
        if i==len(legs): return True
        for g in inserts(f,legs[i]):
            nodes[0]+=1
            if nodes[0]>BUDGET: return False
            if rec(g,i+1): return True
        return False
    return rec((zz(legs[0]),),1)
random.seed(2); res={}
for t in range(CNT):
    cuts=sorted(random.sample(range(1,N-1),K-1)); legs=sorted(b-a for a,b in zip([0]+cuts,cuts+[N-1])); t0=time.time(); how='none within budget'
    if build(legs): how='increasing order'
    else:
        for s in range(SH):
            o=legs[:]; random.shuffle(o)
            if build(o): how='another order'; break
    res[how]=res.get(how,0)+1; print('S%s n=%d: %s (%.0fs)'%(tuple(legs),N,how,time.time()-t0),flush=True)
print('TOTAL',K,'legs',N,'vertices:',res)
