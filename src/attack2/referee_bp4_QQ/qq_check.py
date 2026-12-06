# qq_check.py -- independent check of bp4 (Lemma F + family + BP_J (I),(II)).  Imports nothing from the repo.
# The 32 blocks are transcribed by hand from bp4/REPORT.md section 4 (not read from fam_K1mod4.json).
import sys
EVEN = [(4,11,3,0,2,2),(12,6,2,2,0,2),(15,5,1,4,0,0),(19,10,1,6,2,0),(20,8,1,6,2,0),(22,9,1,6,2,0),
 (25,28,1,8,8,0),(29,29,2,8,8,0),(35,48,1,10,14,0),(37,49,1,10,14,0),(44,50,5,12,14,2),(49,44,4,14,12,2),(54,43,1,16,12,0)]
ODD = [(0,3,1,0,0,0),(7,18,3,2,6,0),(10,21,2,2,6,0),(14,4,1,4,0,0),(17,24,2,4,6,2),(21,17,1,6,6,0),(23,15,2,6,4,2),
 (26,40,1,8,12,0),(27,27,1,8,8,0),(28,32,1,8,8,0),(31,26,1,8,8,0),(32,38,2,8,10,2),(34,36,1,10,10,0),(36,23,1,10,6,0),
 (38,35,1,10,10,0),(39,37,1,10,10,0),(40,33,2,10,8,2),(43,42,1,12,12,0),(53,41,1,16,12,0)]
assert len(EVEN)==13 and len(ODD)==19

def expand(i):
    """return list of (b, leaf, shift) for all dominoes, from blocks, in CELL terms."""
    out=[]
    for part,fam in (('e',EVEN),('o',ODD)):
        for s,v,n,a,b_,c in fam:
            s+=i*a; v+=i*b_; n+=i*c
            assert n>=1
            for j in range(n):
                u=s+j; w=v+n-1-j             # source index u, target index w
                if part=='o': y=2*w          # anti: image (2w,2w+1)
                else: y=2*w+1                # aligned: image (2w+1,2w+2)
                out.append((2*u+1,2*u+2,y-(2*u+1)))
    return out

def frame(k):
    return [(6,8,-6),(7,k+7,k-5),(k+6,3*k+5,-(k-4))]

def check(i):
    K=13+4*i; k=2*K+1; J=2*k+1; N=2*J
    assert J==55+16*i
    dom=expand(i)
    # --- Lemma F hypotheses, stated directly in cells ---
    cells=[(1,2)]+[(c,c+1) for c in range(9,k+5,2)]+[(c,c+1) for c in range(k+8,3*k+3,2)]+[(c,c+1) for c in range(3*k+6,4*k+2,2)]
    assert len(cells)==2*k-4
    assert sorted((b,l) for b,l,_ in dom)==sorted(cells), "domino sources"
    odds=[t for t in range(-k,k+1) if t%2 and t not in (1,-(k-4))]
    evens=[t for t in range(-(k-1),k) if t%2==0 and t not in (0,-6,k-5)]
    assert sorted(t for _,_,t in dom)==sorted(odds+evens), "domino shifts"
    # images of everything
    M=set([0]+list(range(2,N+1)))
    fr=frame(k)
    img={}  # cell -> image
    parts=[]  # (min, leaves, shift)
    def put(x,y):
        assert x not in img; img[x]=y
    for b,l,t in dom+fr:
        parts.append((b,[l],t)); put(b,b+t); put(l,l+t)
    parts.append((3,[4,5],0)); [put(x,x) for x in (3,4,5)]
    Q=3*k+4; parts.append((Q,[],1)); put(Q,Q+1)
    assert sorted(img)==list(range(1,N+1)), "cells partition"
    # M' = M minus images of P,Q,frame ; domino images must tile it exactly
    rest=set(M)
    for x in (3,4,5,Q,6,8,7,k+7,k+6,3*k+5): rest.remove(img[x])
    dimg=[]
    for b,l,t in dom: dimg+= [b+t,l+t]
    assert sorted(dimg)==sorted(rest), "images tile M'"
    # (I): phi bijection onto M
    assert sorted(img.values())==sorted(M), "(I)"
    # shift multiplicities: T\{0,1} once per pair, 0 for P, 1 for Q
    sh=sorted(t for b,l,t in dom+fr)
    assert sh==[t for t in range(-k,k+1) if t not in (0,1)], "shifts T\\{0,1}"
    # --- (II) : minima = B0, and Lemma B matching (J=2k+1) ---
    B=sorted(b for b,_,_ in parts)
    B0=sorted([1,3,6]+list(range(7,2*J,2)))
    assert B==B0, "B==B0"
    def w0(b):
        if b==1: return 0
        if b==3: return 1
        if b==6: return 2
        m,r=divmod(b,4)
        return 2*m+2 if r==3 else 2*m-1
    S=sorted([b-w0(b) for b in B]); assert S==list(range(1,J))+[J+1], "s-values"
    assert sorted(w0(b) for b in B)==list(range(J)), "w-values"
    # --- BP_J literally (a3bool s4): hubs h'=J+t, bottom part {b}+L with |L|=2,0,1 ; sums tile [1,3J]
    sums=[]; w={b:w0(b) for b in B}
    cellsall=[]
    for b,L,t in parts:
        h=J+t
        assert len(L)==(2 if t==0 else 0 if t==1 else 1) and all(l>b for l in L)
        sums+=[b-w[b],b+h]+[l+h for l in L]; cellsall+=[b]+L
    assert sorted(cellsall)==list(range(1,2*J+1))
    assert sorted(sums)==list(range(1,3*J+1)), "BP_J sums"
    assert sorted(J+t for _,_,t in parts)==list(range(J-k,J+k+1)), "hub set = [J-k,J+k]"
    return J

if __name__=="__main__":
    n=int(sys.argv[1]) if len(sys.argv)>1 else 300
    for i in range(n+1): check(i)
    print("all ok for i=0..%d (J=55..%d)"%(n,55+16*n))
