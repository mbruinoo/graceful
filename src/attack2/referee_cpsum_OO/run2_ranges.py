import sys
from cpref import *
# ---- R7: all admissible L, q<200, n from 2q-1 to 5Q+12 (past the claimed range)
def hs(n, q):  # (h,s) from (n,q)
    return n-q, n-2*q+1
bad=[]; inst=0; adm_none=[]; worknotadm=[]; admnotwork=0
inrange_noadm=[]
lowest_fail_outside = {}
for q in range(2, 200):
    Q, e = divmod(q, 2)
    for n in range(2*q-1, 5*Q+13):
        h, s = hs(n, q)
        if s > h+1 or s < 0: continue
        claimed = (n <= 5*Q-1+4*e)
        adm = []
        works = []
        for L in range(-3, n+4):
            pcs = r7_pieces(n, Q, e, L)
            a = r7_admissible(n, Q, e, L)
            sg = assemble(pcs, n)
            ok = sg is not None and is_cp(sg, h, s)
            if a: adm.append(L)
            if ok: works.append(L)
            if a and claimed:
                inst += 1
                if not ok: bad.append((q, n, L))
            if ok and not a: worknotadm.append((q, n, L))
        if claimed and not adm: inrange_noadm.append((q, n))
        if not claimed:
            lowest_fail_outside[(q, n)] = (adm, works)
print('R7 admissible instances in claimed range (q<200):', inst, 'failures:', len(bad), bad[:10])
print('claimed-range (q,n) with no admissible L:', inrange_noadm[:10], len(inrange_noadm))
print('L working but with a negative piece length:', len(worknotadm), worknotadm[:10])
# outside the claimed range
outs = [(k, v) for k, v in lowest_fail_outside.items() if v[0] or v[1]]
print('outside claimed range, (q,n) with admissible or working L:', len(outs), outs[:5])
# admissible L range formula check for claimed range
mism=[]
import math
for q in range(2,200):
    Q,e=divmod(q,2)
    for n in range(2*q-1,5*Q+4*e):
        adm=[L for L in range(-3,n+4) if r7_admissible(n,Q,e,L)]
        lo=max(0, -(-(n-3*Q)//2), n-4*Q+1-2*e)
        hi=min(n-3*Q, (n-2*Q)//2, n+1-2*e-3*Q)
        if adm != list(range(lo,hi+1)): mism.append((q,n,adm[:2],lo,hi))
print('admissible L = [max(0,ceil((n-3Q)/2),n-4Q+1-2e), min(n-3Q,floor((n-2Q)/2),n+1-2e-3Q)] mismatches:', len(mism), mism[:3])
