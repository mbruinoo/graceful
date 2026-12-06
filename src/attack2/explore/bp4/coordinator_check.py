import json
from collections import Counter
D=json.load(open('src/attack2/explore/bp4/fam_K1mod4.json'))
bad=[]
for i in range(0,400):
    K=13+4*i; k=2*K+1; J=2*k+1; N=2*J
    sh={}  # cell -> shift
    pairs=[]  # (b,l,t)
    pairs+= [(6,8,-6),(7,k+7,k-5),(k+6,3*k+5,-(k-4))]
    for part,s,v,n,a,b,c in D['blocks']:
        s+=i*a; v+=i*b; n+=i*c
        for j in range(n):
            u=s+j; w=v+n-1-j
            t=2*(w-u)-(1 if part=='o' else 0)
            pairs.append((2*u+1,2*u+2,t))
    for b,l,t in pairs:
        for x in (b,l):
            if x in sh: bad.append((J,'dup cell',x))
            sh[x]=t
    for x in (3,4,5):
        if x in sh: bad.append((J,'P'))
        sh[x]=0
    Q=3*k+4
    if Q in sh: bad.append((J,'Q'))
    sh[Q]=1
    ok = set(sh)==set(range(1,N+1))
    img=sorted(x+t for x,t in sh.items())
    ok &= img==[0]+list(range(2,N+1))
    ts=Counter(t for b,l,t in pairs)
    ok &= set(ts)==set(range(-k,k+1))-{0,1} and all(c==1 for c in ts.values())
    B=sorted([b for b,l,t in pairs]+[3])
    B0=sorted({1,3,6}|set(range(7,N,2)))
    # Q is a single cell: is it in B0? report it
    ok &= (B==B0 or sorted(B+[Q])==B0)
    ok &= all(b<l for b,l,t in pairs)
    if not ok: bad.append((J,'fail'))
print('J from 55 to',55+16*399,'bad',bad[:5], 'Q odd?', Q%2)
