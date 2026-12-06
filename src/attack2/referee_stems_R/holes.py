import json,glob
from check_stored import hyp
files=sorted(glob.glob('../explore/stems3/certs_*.jsonl'))+['../referee_stems_M/certs_A3q1_mixed.jsonl']
n=0
for f in files:
  for line in open(f):
    d=json.loads(line);J,A,q,core=d['J'],d['A'],d['q'],d['core']
    if not all(sm for st in core for sm,x in st[1]): continue
    r,s,T,B=hyp(J,A,q,core); assert all(r.values())
    hubtop=A%2==1; side=T if hubtop else B
    lo=0 if hubtop else 1
    hubs=[st[0][-1] for st in core]
    # window from (P)
    wl=(T if hubtop else B+1)-(s+J); wh=(T if hubtop else B+1)+J-1-(s+1)
    assert wh-wl+1==2*J-1 and all(wl<=h<=wh for h in hubs)
    # same-side path coords below hub
    for st in core:
        c=st[0]; h=c[-1]
        for k in range(A-2,0,-2): assert c[k-1]<h
    # holes
    pathside=set(x for st in core for k,x in enumerate(st[0],1) if (k%2==1)==hubtop)
    holes=[x for x in range(lo,wh+1) if x not in pathside]
    leafset={x:(st[0][-1]) for st in core for sm,x in st[1]}
    assert len(holes)==J-1 and all(x in leafset for x in holes),(J,A,q,len(holes))
    Dn=sum(max(0,st[0][-1]-x) for st in core for sm,x in st[1])
    lhs=sum(leafset[x]-x for x in holes)
    assert Dn>=lhs and Dn>=(J-1)*wl-sum(holes)
    n+=1
print('hole facts verified on',n,'stored same-side cores')
