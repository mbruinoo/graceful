from cpref import *
NMAX=150
inst=0; bad=[]; per={}
for e in (0,1):
    for Q in range(1,40):
        p=3*Q-1+2*e; r=2*Q-1+2*e
        if p+r>NMAX: break
        for w in low_options(Q,e):
            J1=patch_low(Q,e,w)[0]
            for t in range(-1,Q):
                J2=T_patch(Q,e,t)[0]
                m=0
                while J1+J2+m*p<=NMAX:
                    n,pcs=slide_pieces(Q,e,w,t,m)
                    q=2*Q+e; h=n-q; s=n-2*q+1
                    assert 0<=s<=h+1
                    sg=assemble(pcs,n)
                    ok=sg is not None and is_cp(sg,h,s)
                    inst+=1
                    if not ok: bad.append((Q,e,w,t,m))
                    m+=1
print('slide admissible (patch,t,m) combos with n<=150:',inst,'failures',len(bad),bad[:10])
# probe outside the stated parameter ranges (u in [-2,Q+3], t in [-3,Q+2], m<=3)
works_out=[];tot_out=0
for e in (0,1):
    for Q in range(1,12):
        p=3*Q-1+2*e
        for u in range(-2,Q+4):
            for t in range(-3,Q+3):
                if 0<=u<=Q and -1<=t<=Q-1: continue
                for m in range(0,3):
                    try:
                        n,pcs=slide_pieces(Q,e,('F',u),t,m)
                    except Exception: continue
                    q=2*Q+e;h=n-q;s=n-2*q+1
                    if n<1 or s<0 or s>h+1: continue
                    sg=assemble(pcs,n); tot_out+=1
                    if sg is not None and is_cp(sg,h,s): works_out.append((Q,e,u,t,m))
print('outside stated (u,t) ranges: tried',tot_out,'working',len(works_out),works_out[:10])
