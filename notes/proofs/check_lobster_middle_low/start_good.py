# endings with a good letter for make_tree: every end piece of 2 to 10 nodes, and what make_small left open.  usage: start_good.py OPENFILE ..
def nd(l,sp,sd): return (1+(l==2)) if sp==sd else int(l>0)
def cnt(w,s):
    z=[0,0]
    for ch in w:
        for t in(0,1): z[t]+=nd(int(ch),s,t)
        s^=1
    return z
def legal(w): return not any(r in w for r in("000","111111","202020","020202"))
def words(m,w=""):
    if m==0: yield w;return
    for l in range(3):
        if l<m and legal(w+str(l)): yield from words(m-l-1,w+str(l))
G=set()
for m in range(2,11):
    for y in words(m):
        for t in range(1,cnt(y,len(y)&1)[1]): G.add((m,y,t))
import sys
for f in sys.argv[1:]:
    for l in open(f):
        if l.startswith('OPEN'):
            _,y,q=l.split(); q=int(q); b=cnt(y,len(y)&1)[1]
            for t in(q,q+1):
                if 1<=t<b: G.add((sum(map(int,y))+len(y),y,t))
for m,y,t in sorted(G):
    for s in(0,1): print(y,t,s)
