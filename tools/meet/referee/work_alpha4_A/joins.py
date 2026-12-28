import random
from common import build, alpha_ok
import build as b
b.load()
rng=random.Random(9)
Ts=[(w,q,f) for w,l in b.T.items() for q,f,r in l if not r]
Bs=[(p,w,q,f,r) for (p,w),l in b.B.items() for q,f,r in l]
byp={}
for x in Bs: byp.setdefault(x[0],[]).append(x)
def exitq(word,num,cap):
    n,E,first,last=build(word,cap); r=alpha_ok(n,E,num); assert r, ("not alpha",word)
    col,sz=r; return sz[col[last]]-1-num[last], num[first]
def num_of_T(f): return list(map(int,f[5:]))
# ring
k=0
while k<1000:
    u,q,f=rng.choice(Ts); p,v,q2,g,r=rng.choice(byp.get(q,Bs))
    if p!=q: continue
    new=b.ring(u,num_of_T(f),v,b.block(v,g,r))
    assert exitq(u+v,new,True)[0]==q2; k+=1
print("ring",k)
# reversal (block turned over), B and T rows
for k in range(1000):
    p,v,q,g,r=rng.choice([x for x in rng.sample(Bs,50) if x[4]] or Bs)
    num=b.block(v,g,r); e,first=exitq(v,num,False); assert (first,e)==(p,q),(v,p,q,first,e)
print("reversal",1000)
# shared node
olds=[(w,f) for w,q,f in Ts if q==0 and w[-1] in 'abd']
new0=[x for x in byp[0] if x[1][0] in 'abd']
first={'0':('d','d'),'1':('d','a'),'2':('d','b')}
k=0
while k<1000:
    w,f=rng.choice(olds); u,y=w[:-1],w[-1]; p,seg,q2,g,r=rng.choice(new0); z,v=seg[0],seg[1:]
    cand=[l for l,pair in first.items() if sorted(pair)==sorted((y,z))]
    if not cand: continue
    l=cand[0]
    new=b.shared(u,y,z,l,(y,z)==first[l],num_of_T(f),v,b.block(seg,g,r))
    assert exitq(u+l+v,new,True)[0]==q2; k+=1
print("shared",k)
# cap as a first block, and the far end leaf
k=0
while k<1000:
    p,v,q,g,r=rng.choice(byp[0])
    new=b.ring('',[0],v,b.block(v,g,r)); assert exitq(v,new,True)[0]==q; k+=1
print("cap",k)
k=0
ends=[x for x in Ts if x[1]==0]
while k<1000:
    u,q,f=rng.choice(ends)
    new=b.ring(u,num_of_T(f),'e',[0]); exitq(u+'e',new,True); k+=1
print("far leaf",k)
