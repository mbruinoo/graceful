import sys
for l in sys.stdin:
    A={}
    for e in l.split():
        a,b=map(int,e.split('-')); A.setdefault(a,[]).append(b); A.setdefault(b,[]).append(a)
    big=[v for v in A if len(A[v])>2]
    if len(big)!=1: print('not a spider',big); continue
    L=[]
    for y in A[big[0]]:
        p,q,k=big[0],y,1
        while len(A[q])==2: p,q=q,next(z for z in A[q] if z!=p); k+=1
        L.append(k)
    print('S(%s)'%','.join(map(str,sorted(L))))
