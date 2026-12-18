# Bridge by hand, tested.  v a bridge between halves A (root a) and B (root b), |A|=p, |B|=q.
# Construction: take an interlaced labelling of A+v with v a leaf at 0 (every bracket crosses one gap; g labels lie left of it),
# open that gap by q, and drop B into it as a solid block, labelled gracefully with b at block position q-g (or its flip g-1).
# Then old lengths 1..p become q+1..q+p, the block gives 1..q-1, and the bracket 0-b has length q.  Needs 1 <= g <= q.
# Question: for which bridges (T,v) does this work, in at least one of the two orders (A,B) / (B,A)?
import sys
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import defaultdict
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
can=defaultdict(set)     # rooted tree -> labels its root can take in a graceful labelling
alp=defaultdict(set)     # rooted tree A at a -> g values of interlaced labellings of A+v with leaf v at 0
bridges={}               # n -> {(tree,rootedat v): (A,B)}
zero=defaultdict(set)    # n -> pairs carrying 0
for m in range(1,M+1):
    br={}
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        for x in range(m+1): can[ahu(adj,x)].add(x)
        if len(adj[0])==1:
            # interlaced: some gap g (between g-1 and g) crossed by every bracket
            for g in range(1,m+1):
                if all(p<g<=p+i+1 for i,p in enumerate(pos)): alp[ahu(adj,adj[0][0],0)].add(g)
        for x in range(m+1):
            if len(adj[x])==2:
                key=(min(ahu(adj,y) for y in range(m+1)),ahu(adj,x))
                br[key]=tuple(ahu(adj,y,x) for y in adj[x])
                if x==0: zero[m+1].add(key)
    bridges[m+1]=br
can['()'].add(0)
def size(s): return s.count('(')
for n in sorted(bridges):
    br=bridges[n]; ok=0; okz=0; miss=[]
    for key,(A,B) in br.items():
        w=False
        for X,Y in ((A,B),(B,A)):
            q=size(Y)
            for g in alp[X]:
                if g<=q and ((q-g) in can[Y] or (g-1) in can[Y]): w=True
        ok+=w
        if key in zero[n]:
            okz+=w
            if not w: miss.append(key[1])
    print('n=%d bridges %d, carry 0: %d, block construction works: %d'%(n,len(br),len(zero[n]),okz),flush=True)
    for s in miss[:12]: print('    not reached:',s)
