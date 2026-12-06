import sys; sys.path.insert(0,'.')
from bases import *; from chk import check
def rng(a,b): return list(range(a,b+1))
bad=[]; cnt=0
for J in range(3,80):
  for M in range(1,5):
    if J%4 in (2,3) and J not in (3,6):
        if M>=2 and ((J%4==2 and J<10) or J<7): continue
        if M==1 and ((J%4==2 and J<10) or J<7): continue
    st=base(J,M); assert check(st,[M]*J) is None
    sm=seams(st)
    # seams where every hub's mid > p (eligible)
    el=[(p,t,c,q) for (p,t,c,q) in sm if q==0]
    cnt+=1
    k=J//2
    exp=None
    if J%4==1 or J==3 or (J%4==3 and M>=2): exp=rng(-((J-1)//2),(J-1)//2)
    if J%4==0 or J==6: exp=[x for x in rng(-(J//2),J//2) if x!=0]
    if J%4==2 and J>=10 and M>=2:
        kk=J//2; exp=[x for x in rng(-(kk+1),kk) if x not in(-kk,-1)]
    if J%4==3 and J>=7 and M==1:
        kk=(J-1)//2; exp=[x for x in rng(-(kk+1),kk) if x!=-(kk-1)]
    if J%4==2 and J>=10 and M==1: exp=None
    # all seams (any q) :
    if not el:
        if not (J%4==2 and M==1) : bad.append(('noseam',J,M,sm))
        continue
    for (p,t,c,q) in el:
        if c!=J: bad.append(('offset',J,M,p,t,c))
        sh=shifts(st,p,t)
        if exp is not None and sh!=sorted(exp): bad.append(('shifts',J,M,p,t,sh,exp))
    # specific seam positions claimed
    if (J%4 in(0,1,3) or J>=10) and not (J%4==3 and M==1) and J not in (3,6) and J%4!=2 or (J%4==2 and J>=10 and M>=2):
        if not any(p==2*J and t==J for p,t,c,q in el): bad.append(('seam(2J,J) missing',J,M))
    if J%4==3 and J>=7 and M==1:
        if not any(p==2*J-1 and t==J-1 for p,t,c,q in el): bad.append(('seam(2J-1,J-1) missing',J,M))
        if len(el)!=1: bad.append(('seam not unique',J,M,el))
    if J==3 and not any((p,t)==(5,2) for p,t,c,q in el): bad.append(('J3 seam',M))
    if J==6 and not any((p,t)==(10,4) for p,t,c,q in el): bad.append(('J6 seam',M))
print(cnt,len(bad)); print(bad[:12])
# J=2 mod 4, M=1: no seam with q==0 ? and any seam at all besides trivial
for J in range(10,120,4):
    st=base(J,1); sm=seams(st)
    print(J,[(p,t,c,q) for p,t,c,q in sm][:4], end=' | ')
