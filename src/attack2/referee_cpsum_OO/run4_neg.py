from cpref import *
import random
noop=[0]
random.seed(1)
def hs(n,q): return n-q, n-2*q+1
def neg_pieces(pcs, n, h, s):
    """perturb each nonempty piece's shift by +-1,+-2, and move each internal boundary by +-1 (tiling preserved);
       return (count, accepted list)"""
    acc=[]; cnt=0
    base=assemble(pcs,n)
    pcs=list(pcs)
    for i,(lo,hi,d) in enumerate(pcs):
        if lo>hi: continue
        for dl in (-2,-1,1,2):
            q2=list(pcs); q2[i]=(lo,hi,d+dl)
            sg=assemble(q2,n); cnt+=1
            if sg is not None and is_cp(sg,h,s): acc.append(('shift',i,dl))
        # endpoint: move hi (and neighbour lo) by +-1 keeping tiling, using the next piece in list order if adjacent
        for j,(lo2,hi2,d2) in enumerate(pcs):
            if j!=i and lo2==hi+1 and lo2<=hi2 :
                for dl in (-1,1):
                    q2=list(pcs); q2[i]=(lo,hi+dl,d); q2[j]=(lo2+dl,hi2,d2)
                    if lo<=hi+dl and lo2+dl<=hi2+1:
                        sg=assemble(q2,n); cnt+=1
                        if sg is not None and is_cp(sg,h,s) and not (sg==base).all(): acc.append(('bdry',i,j,dl))
                        elif sg is not None and (sg==base).all(): noop[0]+=1
                break
        # one-sided endpoint perturbation (breaks tiling) must be rejected as well
        for dl in (-1,1):
            q2=list(pcs); q2[i]=(lo,hi+dl,d); sg=assemble(q2,n); cnt+=1
            if sg is not None and is_cp(sg,h,s): acc.append(('hi',i,dl))
    return cnt,acc
tot=0; acc_all=[]; inst=0; skipped_empty=0
# R7
for q in list(range(2,40))+[57,100,151,198]:
    Q,e=divmod(q,2)
    for n in sorted(set(random.sample(range(2*q-1,5*Q+4*e),min(3,max(1,5*Q+4*e-(2*q-1)))))):
        h,s=hs(n,q)
        adm=[L for L in range(0,n+1) if r7_admissible(n,Q,e,L)]
        for L in {adm[0],adm[-1],adm[len(adm)//2]}:
            pcs=r7_pieces(n,Q,e,L)
            sg=assemble(pcs,n); assert is_cp(sg,h,s)
            c,a=neg_pieces(pcs,n,h,s); tot+=c; inst+=1
            acc_all+= [('R7',q,n,L,x) for x in a]
# slide: whole pieces list incl. patches, slide U/D, reflected top
for e in (0,1):
    for Q in range(1,9):
        p=3*Q-1+2*e
        for w in low_options(Q,e):
            for t in range(-1,Q):
                for m in (0,1,3):
                    n,pcs=slide_pieces(Q,e,w,t,m); q=2*Q+e; h,s=hs(n,q)
                    sg=assemble(pcs,n); assert is_cp(sg,h,s)
                    c,a=neg_pieces(pcs,n,h,s); tot+=c; inst+=1
                    acc_all+=[('slide',Q,e,w,t,m,x) for x in a]
print('boundary moves that leave sigma unchanged (equal-shift neighbours; not perturbations):',noop[0])
print('numeric negative controls: instances',inst,'perturbations',tot,'accepted by checker (should be 0):',len(acc_all),acc_all[:10])
