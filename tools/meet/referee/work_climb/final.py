# referee A: verify all found numberings; redo counts with other nesting orders; five graceful. python3 -I final.py <dir>
import sys, itertools, random
from math import ceil
exec(open(__file__.replace('final.py','trees.py')).read().split('T=alltrees(16)')[0])
trees={}
for l in open(SC+'/short_trees.txt'):
    v=list(map(int,l.split())); trees[v[0]]=(v[1],v[3:])
cnt=0; small=0
for x in 'abcd':
    for l in open(SC+'/out_part_a'+x):
        v=list(map(int,l.split())); n,par=trees[v[0]]; assert v[1]==1 and len(par)==n-1 and n>=17
        verify(par,v[3:],ceil(10*n/13)); cnt+=1
assert cnt==len(trees); print('short trees verified',cnt)
# other nesting orders (equal w interleaved), h without S_0
W=[3,3,4,4,4,7,8,8];B=[1,2,1,2,3,4,4,5];M=[1,1,1,2,1,1,2,1]
def perms(cnt):
    if not any(cnt.values()): yield []; return
    for k in cnt:
        if cnt[k]:
            cnt[k]-=1
            for p in perms(cnt): yield [k]+p
            cnt[k]+=1
def hof(br):
    S=0;C=0;Ss=[];h=0;tot=[]
    for i in br: tot.append(S); S+=W[i]
    for i in br:
        h+=any(C<=x<C+B[i] for x in tot[1:]); C+=B[i]
    return h
from math import comb
ANY=len(sys.argv)>2; random.seed(1); triples=n_trees=mx=0
for l in open(SC+'/short.txt'):
    v=list(map(int,l.split())); c,Wt,size=v[:8],v[8],v[9]
    seq=[]; best=1
    groups=[(0,1),(2,3,4),(5,),(6,7)]
    opts=[list(perms({i:c[i] for i in g})) for g in groups]
    h0=hof([i for i in range(8) for _ in range(c[i])]); assert h0==size-Wt+sum((1,1,1,1,1,2,2,2)[i]*c[i] for i in range(8))
    base=[i for i in range(8) for _ in range(c[i])]
    if ANY:
        hmax=h0
        for trial in range(600):
            o=base[:]; random.shuffle(o); hmax=max(hmax,hof(o))
    else: hmax=max(hof(sum(o,[])) for o in itertools.product(*opts))
    sz=size-h0+hmax
    for s in range(300):
        for t in range(300):
            n=1+Wt+2*s+t
            if n>=17 and sz+(5*s+1)//3+t<ceil(10*n/13):
                triples+=1; k=1
                for i in range(8): k*=comb(c[i]+M[i]-1,c[i])
                n_trees+=k; mx=max(mx,n)
print('with other orders: (mix,s,t)',triples,'trees',n_trees,'largest',mx)
def graceful(par):
    n=len(par)+1
    return any(len({abs(f[i]-f[p]) for i,p in enumerate(par,1)})==n-1 for f in itertools.permutations(range(n)))
print('five graceful',[graceful(p) for p in FIVE_PAR])
