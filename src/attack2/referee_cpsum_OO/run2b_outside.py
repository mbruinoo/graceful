from cpref import *
badadm=[]; maxn={}; extra=[]
for q in range(2,200):
    Q,e=divmod(q,2)
    for n in range(5*Q+4*e, 8*Q+12):
        h,s=n-q,n-2*q+1
        for L in range(0,n+1):
            if r7_admissible(n,Q,e,L):
                sg=assemble(r7_pieces(n,Q,e,L),n)
                ok=sg is not None and is_cp(sg,h,s)
                if not ok: badadm.append((q,n,L))
                maxn[q]=max(maxn.get(q,0),n)
bad_rel=[(q,v-(5*(q//2)-1+4*(q%2))) for q,v in maxn.items()]
print('outside claimed n-range: admissible L that fail:',len(badadm),badadm[:5])
mx=[ (q, maxn[q], 6*(q//2)-2+4*(q%2)) for q in maxn]
print('max n with admissible L equals 6Q-2+4e for all q?', all(a==c for q,a,c in mx), [m for m in mx if m[1]!=m[2]][:5])
