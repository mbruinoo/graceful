# Even-sized bridges missed by the block construction: is there a labelling with v=0 that is
# "doubling shape plus one leaf", i.e. deleting one leaf (not the 0 vertex) and closing up leaves a graceful
# labelling in which every odd label is a leaf?  Uses the small-tree table (tools/smalldb.py).
import sys,re,sqlite3
sys.argv=[sys.argv[0],'9']
exec(open('../gog/levels.py').read().split('level={')[0])
db=sqlite3.connect('../../../../small.db')
miss=[k for k in set(re.findall(r'not reached: (\S+)',open('bridge.out').read())) if k.count('(')%2==0]
tot=0; ok=0
for k in sorted(miss,key=len):
    m=k.count('(')-1; best=None; nl=0
    for (ps,) in db.execute("select pos from lab where m=? and root0=?",(m,k)):
        pos=tuple(map(int,ps.split(','))); nl+=1
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        for a in range(1,m+1):
            if len(adj[a])!=1: continue
            q=remove(pos,{a})
            if not q: continue
            adj2=[[] for _ in range(m)]
            for i,p in enumerate(q): adj2[p].append(p+i+1); adj2[p+i+1].append(p)
            if all(len(adj2[x])==1 for x in range(1,m,2)):
                best=(pos,a); break
        if best: break
    tot+=1; ok+=bool(best)
    print('n=%d %s: %d labellings with 0 on v; doubling+one leaf: %s'%(m+1,k,nl,('yes, e.g. brackets start at %s, last leaf at label %d'%best) if best else 'NO'),flush=True)
print('covered %d of %d'%(ok,tot))
