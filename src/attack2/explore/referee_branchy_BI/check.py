# Independent referee checks for branchy REPORT (written from the definition; no branchy.py)
import itertools, sys
from collections import Counter

def is_block(m, arms):
    """arms: list of (root_label, [(parent_label, child_label), ...]) ; leaves are arms with no edges.
    Definition: labels = lengths = {m+1..m+N}; root edge goes to hub 0."""
    labels=[]; lengths=[]
    for root, edges in arms:
        labels.append(root); lengths.append(root)        # root-hub edge, hub = 0
        for p,c in edges:
            labels.append(c); lengths.append(abs(p-c))
    N=len(labels)
    tgt=list(range(m+1,m+N+1))
    return sorted(labels)==tgt and sorted(lengths)==tgt

def thmS(m,c,k):
    assert k%2==1 and k<=2*m+1 or k%2==0 and k<=2*m
    j=(k-1)//2 if k%2 else (k-2)//2
    arms=[]; used=set()
    for i in range(k):
        ch=[m+1+i+k*t for t in range(c)]
        if k%2: p=(j+i)%k
        else: p=2*j-2*i if i<=j else 4*j+3-2*i
        r=2*m+2+k*(c-1)+i+p
        arms.append((r,[(r,x) for x in ch])); used|={r,*ch}
    a=m-j
    N=k*(c+1)+a
    for l in range(m+1,m+N+1):
        if l not in used: arms.append((l,[]))
    return N,a,arms

cnt=0
for m in range(0,11):
    for c in range(1,5):
        ks=[k for k in range(1,2*m+2) if (k%2==1) or (k<=2*m)]
        for k in ks:
            N,a,arms=thmS(m,c,k)
            assert sum(1 for r,e in arms if not e)==a
            assert is_block(m,arms),(m,c,k)
            # extra leaves on top
            for e in range(1,3):
                arms2=arms+[(m+N+t,[]) for t in range(1,e+1)]
                assert is_block(m,arms2)
            cnt+=1
print("Theorem S blocks verified:",cnt)

# Lemma G: glue to graceful path (zigzag) with 0 at an end, plus a second tower
def zigzag(m):
    lab=[];lo,hi=0,m
    for i in range(m+1):
        lab.append(lo if i%2==0 else hi)
        if i%2==0: lo+=1
        else: hi-=1
    return lab
def graceful(edges,nv):
    # edges list of (u,v) labels
    L=sorted(abs(u-v) for u,v in edges); V=sorted({x for e in edges for x in e})
    return L==list(range(1,len(edges)+1)) and V==list(range(len(edges)+1))
for m in range(1,9):
    lab=zigzag(m); E=[(lab[i],lab[i+1]) for i in range(m)]
    assert graceful(E,m+1) and lab[0]==0
    for c in range(1,4):
        for k in range(1,2*m+2):
            if k%2==0 and k>2*m: continue
            N,a,arms=thmS(m,c,k)
            E2=list(E)
            for r,es in arms:
                E2.append((0,r)); E2+=es
            assert graceful(E2,0),(m,c,k)
            # tower: second block at offset m+N hung on same 0
            N2,a2,arms2=thmS(m+N,1,1)
            E3=list(E2)
            for r,es in arms2: E3.append((0,r)); E3+=es
            assert graceful(E3,0)
print("Lemma G glue + tower OK")

# Worked examples
# Lemma G example
E=[(1,2),(2,0)]
blk=[(10,[(10,3),(10,6)]),(12,[(12,4),(12,7)]),(11,[(11,5),(11,8)]),(9,[])]
assert is_block(2,blk)
E2=E+[x for r,es in blk for x in [(0,r)]+es]; assert graceful(E2,0)
N,a,arms=thmS(2,2,3); assert sorted(arms)==sorted(blk), arms
# Theorem S example
N,a,arms=thmS(3,3,5)
print("S example:",sorted(arms)); 
exp=[(20,[(20,4),(20,9),(20,14)]),(22,[(22,5),(22,10),(22,15)]),(24,[(24,6),(24,11),(24,16)]),(21,[(21,7),(21,12),(21,17)]),(23,[(23,8),(23,13),(23,18)]),(19,[])]
assert sorted(arms)==sorted(exp) and a==1
print("root 20 lengths",[20-x for x in (4,9,14)])
# m=1,k=4 fork example and hooked
f=[(9,2,7),(13,3,10),(12,4,8),(11,5,6)]
assert is_block(1,[(r,[(r,x),(r,y)]) for r,x,y in f]) and all(r==x+y for r,x,y in f)
h=[(17,3,14),(15,5,10),(13,6,7),(12,4,8),(11,2,9)]
assert is_block(1,[(r,[(r,x),(r,y)]) for r,x,y in h]+[(16,[])]) and all(r==x+y for r,x,y in h)
# gap example m=1,k=5
g=[(7,10,11),(12,3,4),(14,8,9),(16,5,6),(15,2,13)]
assert is_block(1,[(r,[(r,x),(r,y)]) for r,x,y in g])
print("worked examples OK")

# single broom / chair exhaustive, from definition
def shape_exists(shape,m,a):
    N=4+a; rng=range(m+1,m+N+1)
    for rho,x,y,z in itertools.permutations(rng,4):
        if shape=='broom': es=[(rho,x),(x,y),(x,z)]
        else: es=[(rho,x),(x,y),(rho,z)]   # chair: root has leaf z and inner child x; x has leaf y
        used={rho,x,y,z}
        arms=[(rho,es)]+[(l,[]) for l in rng if l not in used]
        # arm edges listed as (parent,child); is_block uses child labels + root
        if is_block(m,arms): return True
    return False
for shape in ('broom','chair'):
    res=[]
    for m in range(0,7):
        amin=None
        for a in range(0,3*m+6):
            if shape_exists(shape,m,a):
                amin=a;break
        # monotone check a few above
        assert all(shape_exists(shape,m,amin+t) for t in range(1,3))
        res.append(amin)
    print(shape,res)
    pred=[3*m for m in range(7)] if shape=='broom' else [2*m if m%2==0 else 2*m-1 for m in range(7)]
    print(' predicted',pred, 'MATCH' if pred==res else 'MISMATCH')
