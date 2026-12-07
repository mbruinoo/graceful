# Independent test of REPORT 2.3 construction and of the structural claims in its proof.
import sys, itertools
def labelling_ok(m, y, Z):
    """w=0; centres at m and y; leaves of y-centre = Z, leaves of m-centre = the rest of [1,m-1]\{y}. Graceful from definition?"""
    X=[t for t in range(1,m) if t!=y and t not in Z]
    labs=[0,m,y]+list(Z)+X
    lens=[m,y]+[abs(y-z) for z in Z]+[m-x for x in X]
    return sorted(labs)==list(range(m+1)) and sorted(lens)==list(range(1,m+1))
def predicted_Z(m,d,j_choice_pairs_midpoint):
    pass
def construct(m,d,j):
    y=m-d
    chain=list(range(d,y,d))
    cells=list(range(y+1,m))
    pairs=[(z,m+y-z) for z in cells if z<m+y-z]
    mid=[z for z in cells if 2*z==m+y]
    U=[]
    if j%2==1:
        assert mid, "midpoint needed"
        U+=mid
    need=j//2 if j%2==0 else (j-1)//2
    assert need<=len(pairs)
    for p in pairs[:need]: U+=list(p)
    return y,chain+U
# (1) every (d,j) allowed by the rule gives a valid labelling, for all m up to MM
MM=int(sys.argv[1]); bad=0; cnt=0
for m in range(4,MM+1):
    for d in range(1,m//2+1):
        if m%d: continue
        for j in range(0,d):
            if d%2==1 and j%2==1: continue
            y,Z=construct(m,d,j)
            cnt+=1
            if len(Z)!=m//d-2+j or not labelling_ok(m,y,Z): bad+=1; print("BAD construct",m,d,j)
print("constructions checked",cnt,"bad",bad)
# (2) structure: enumerate ALL Z subsets for m<=SM and check solutions are exactly the predicted ones
SM=int(sys.argv[2]); sols_total=0; unexpected=0
for m in range(4,SM+1):
    pred=set()
    for d in range(1,m//2+1):
        if m%d: continue
        for j in range(0,d):
            if d%2==1 and j%2==1: continue
            # all mirror-closed U with |U|=j (not just the first pairs)
            y=m-d; chain=list(range(d,y,d)); cells=list(range(y+1,m))
            pairs=[(z,m+y-z) for z in cells if z<m+y-z]; mid=[z for z in cells if 2*z==m+y]
            for npair in range(len(pairs)+1):
                for usemid in ([0,1] if mid else [0]):
                    if 2*npair+usemid!=j: continue
                    for ch in itertools.combinations(pairs,npair):
                        U=[z for p in ch for z in p]+(mid if usemid else [])
                        pred.add((y,tuple(sorted(chain+U))))
    found=set()
    for y in range(1,m):
        rest=[t for t in range(1,m) if t!=y]
        for r in range(len(rest)+1):
            for Z in itertools.combinations(rest,r):
                if labelling_ok(m,y,Z): found.add((y,Z))
    sols_total+=len(found)
    if found!=pred:
        unexpected+=1; print("STRUCTURE MISMATCH m=",m,"found-pred",sorted(found-pred)[:5],"pred-found",sorted(pred-found)[:5])
    # also: all found y >= m/2 ?
    assert all(2*y>=m for y,_ in found)
print("structure test m<=",SM,"labellings",sols_total,"mismatching m's",unexpected)
