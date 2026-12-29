"""The hand steps of the proof, tested: the 20 small pieces (§4), the side bound (§2), '96 nodes is long' (§1)."""
import itertools, random
from common import *
from build import hand_U, long_cuts
rows=0
for m in (1,2):
    for w in itertools.product(range(4),repeat=m):
        nodes,edges,sp,lab=hand_U(list(w)); col=check_alpha(nodes,edges,lab); c=counts(nodes,col)
        u,x=sp[0],sp[-1]; depth=lambda v:c[col[v]]-1-lab[v]
        d,p,delta=lab[u],depth(u),depth(x)
        assert d<=1 and p<=(1 if m==1 else 4) and delta<=(0 if m==1 else 2),(w,d,p,delta); rows+=1
print('small pieces right:',rows)
words=0; worst=99
for L in range(1,12):
    for w in itertools.product(range(4),repeat=L):
        n=sum(NODES[a] for a in w); own=[0,0]
        for i,a in enumerate(w):
            o,t={0:(1,0),1:(1,1),2:(2,1),3:(3,1)}[a]; own[i%2]+=o; own[1-i%2]+=t
        assert 3*min(own)>=n-4,(w,own); words+=1
        if n>=26: assert min(own)>=8
        if n>=32: assert min(own)>=10
print('side bound right on all words of 1 to 11 letters:',words)
def bad(a,b,c): return all(x in (1,3) for x in (a,b,c)) or (all(x in (0,2) for x in (a,b,c)) and a!=b!=c)
random.seed(1); got=0
while got<20000:
    w=[]; s=0; n=random.randint(96,200)
    while s<n:
        opts=[a for a in range(4) if not (len(w)>=2 and (bad(w[-2],w[-1],a) or w[-2:]+[a]==[0,0,0])) and not (w==[0] and a==0)]
        a=random.choice(opts); w.append(a); s+=NODES[a]
    assert long_cuts(w),w; got+=1
print('arms of 96 or more nodes meeting the condition, all long:',got)
