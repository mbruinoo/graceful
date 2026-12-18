# Second bridge construction, tested on the bridges the block construction misses (list read from bridge.out).
# Doubling: take a graceful labelling of a smaller tree H, double every label, and hang leaves on the odd labels
# (each odd label is a leaf).  Does every missed (T,v) have a labelling with v=0 of that shape?
# Also the mirrored shape: every label of the wrong parity to the top label... (odd labels all leaves) only.
import sys,re
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
miss=set(re.findall(r'not reached: (\S+)',open('bridge.out').read()))
for m in range(6,M+1):
    got={}
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        if len(adj[0])!=2: continue
        k=ahu(adj,0)
        if k not in miss or len(k)!=2*(m+1): continue
        odd_leaf=all(len(adj[x])==1 for x in range(1,m+1,2))
        lowhalf=sum(1 for x in range(1,m+1,2) if len(adj[x])==1)
        got[k]=max(got.get(k,(False,0)),(odd_leaf,lowhalf))
    for k,(o,l) in got.items(): print('n=%d %s doubling shape: %s (most odd labels on leaves: %d of %d)'%(m+1,k,o,l,(m+1)//2),flush=True)
