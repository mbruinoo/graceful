import sys
sys.path.insert(0,'.')
from bases import base
from chk import check
def fast_seams(stems):
    J=len(stems); edges=[]
    for mid,hub,lv in stems: edges+=[(0,mid),(mid,hub)]+[(hub,l) for l in lv]
    m=len(edges); maxhub=max(h for _,h,_ in stems)
    byup=[[] for _ in range(m+1)]
    for a,b in edges: byup[max(a,b)].append(abs(a-b))
    out=[]; cnt=0; mx=0
    for p in range(0,m+1):
        for L in byup[p]: cnt+=1; mx=max(mx,L)
        if p>=maxhub and mx==cnt: out.append((p,cnt,p-cnt,sum(1 for mid,_,_ in stems if mid<=p)))
    return out
bad=[];n=0
for J in list(range(7,404)):
    if J%4 not in (2,3): continue
    if J%4==2 and J<10: continue
    st=base(J,1)
    if J<=120 or J%20 in (2,3,7,11):
        assert check(st,[1]*J) is None,(J)
    n+=1
    sm=[s for s in fast_seams(st) if s[3]==0]
    if J%4==3:
        k=(J-1)//2
        if sm!=[(2*J-1,J-1,J,0)]: bad.append((J,sm))
        # shifts
        c=J; sh=sorted(h-c for _,h,_ in st)
        exp=sorted(set(range(-(k+1),k+1))-{-(k-1)})
        if sh!=exp: bad.append(('shift',J))
    else:
        if sm: bad.append((J,sm))
print('J=2,3 mod 4 up to 403 (M=1 base of Lemma 20.10/Thm 20.11):',n,'checked; deviations',bad[:5])
