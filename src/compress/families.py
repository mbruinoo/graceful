"""Least jumps on larger trees: spiders, complete binary trees, random trees (./minjumps does the search).
python3 families.py PATH_TO_minjumps [check jumps13.txt]"""
import sys,random,subprocess,collections
from cat_cover import cat_cover,tree_of
def adj_of(n,E):
    g=[[] for _ in range(n)]
    for u,v in E: g[u].append(v); g[v].append(u)
    return g
def spider(k,L):
    E=[];x=1
    for _ in range(k):
        p=0
        for _ in range(L): E.append((p,x));p=x;x+=1
    return x,E
def binary(n): return n,[((i-1)//2,i) for i in range(1,n)]
def rand_tree(n,r):
    s=[r.randrange(n) for _ in range(n-2)];deg=[1]*n
    for v in s: deg[v]+=1
    E=[]
    for v in s:
        u=min(i for i in range(n) if deg[i]==1);E.append((u,v));deg[u]-=1;deg[v]-=1
    E.append(tuple(i for i in range(n) if deg[i]==1));return n,E
def run(exe,trees,lim=20000000):
    for name,(n,E) in trees:
        c=cat_cover(adj_of(n,E)); lb=0 if c==1 else max(2,c-1)
        inp='%d %d %s\n'%(n,lb,' '.join('%d %d'%e for e in E))
        try: o=subprocess.run([exe,str(lim)],input=inp,capture_output=True,text=True,timeout=40).stdout.split(); j,st=int(o[2]),o[3]
        except subprocess.TimeoutExpired: j,st=None,'timeout'
        yield (name,n,c,lb,j,st)
if __name__=="__main__":
    exe=sys.argv[1]; r=random.Random(7)
    if len(sys.argv)>2:
        T=[]
        for i,line in enumerate(open(sys.argv[2])):
            j,*a=map(int,line.split()); n=len(a)+1; g=tree_of(a)
            T.append((j,(n,[(u,v) for u in range(n) for v in g[u] if u<v])))
        res=list(run(exe,T)); print('solver agrees with enumeration on',sum(x[4]==x[0] for x in res),'of',len(res)); sys.exit()
    fam=[('spider %d legs of %d'%(k,L),spider(k,L)) for k,L in [(3,2),(4,2),(5,2),(6,2),(7,2),(8,2),(9,2),(10,2),(12,2),(14,2),(3,5),(3,10),(4,5),(5,4),(6,4)]]
    fam+=[('binary %d'%n,binary(n)) for n in (15,23,31)]
    for x in run(exe,fam): print('%-22s nodes %2d caterpillars %2d lower bound %2d least jumps %s (%s)'%x,flush=True)
    for n in (20,30,40):
        res=list(run(exe,[('random',rand_tree(n,r)) for _ in range(20)]))
        H=collections.Counter((x[2],x[4],x[5]) for x in res)
        print('random',n,'nodes, 20 trees (caterpillars, least jumps, status):',sorted(H.items(),key=str),flush=True)
