# Coverage of deep bridges (0 on a vertex with two neighbours, neither a leaf) by three hand shapes, from the small-tree table:
#   block     one half on consecutive labels, every other bracket crossing it
#   dilation  for some d >= 2 dividing m, every label not a multiple of d is a leaf
#   dil+leaf  deleting one leaf (not the 0 vertex) and closing up gives a dilation shape
import sys,sqlite3
sys.argv=[sys.argv[0],'11']
exec(open('../gog/levels.py').read().split('level={')[0])
db=sqlite3.connect('../../../../small.db')
def adjof(pos):
    m=len(pos); adj=[[] for _ in range(m+1)]
    for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
    return adj
def dil(pos):
    m=len(pos); adj=adjof(pos)
    return any(m%d==0 and all(len(adj[x])==1 for x in range(m+1) if x%d) for d in range(2,m))
def block(pos):
    m=len(pos); adj=adjof(pos)
    for b in adj[0]:
        S={b}; st=[b]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y!=0 and y not in S: S.add(y); st.append(y)
        lo,hi=min(S),max(S)
        if hi-lo+1!=len(S): continue
        if all((min(x,y)<lo and max(x,y)>hi) for x in range(m+1) if x not in S for y in adj[x] if y>x and y not in S): return True
    return False
def dilleaf(pos):
    m=len(pos); adj=adjof(pos)
    for a in range(1,m+1):
        if len(adj[a])==1:
            q=remove(pos,{a})
            if q and dil(q): return True
    return False
for m in range(6,12):
    got={}
    for ps,k in db.execute("select pos,root0 from lab where m=? and kind0='bridge'",(m,)):
        pos=tuple(map(int,ps.split(','))); g=got.setdefault(k,[False,False,False])
        if not g[0] and block(pos): g[0]=True
        if not g[1] and dil(pos): g[1]=True
        if not (g[0] or g[1] or g[2]) and dilleaf(pos): g[2]=True
    n=len(got); b=sum(g[0] for g in got.values()); bd=sum(g[0] or g[1] for g in got.values()); all3=sum(any(g) for g in got.values())
    print('n=%d deep bridges carrying 0: %d | block %d | block or dilation %d | or dilation+leaf %d'%(m+1,n,b,bd,all3),flush=True)
    for k,g in got.items():
        if not any(g): print('     not covered:',k)
