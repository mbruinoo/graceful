# why.py n count : the trees slots.py does not build: the largest number of leaves on one node, and where slot sets are thin
from slots import *
from models import gen,KINDS
from concurrent.futures import ProcessPoolExecutor
n,cnt=int(sys.argv[1]),int(sys.argv[2])
def job(a):
    k,i=a;r=random.Random(k+str(n)+'x'+str(i));A,v=gen(k,n,r);o,s=solve_slots(A,v);T=s.T
    # first branch from below with less than half of its slots, 13 nodes or more
    bad=next((u for u in sorted(range(n),key=lambda u:T.size[u]) if u!=v and T.size[u]>3 and 2*bin(s.S[u]).count('1')<s.F[u]),None)
    return k,o is not None,max(len([w for w in A[u] if len(A[w])==1]) for u in range(n) if u!=v),bad and (T.size[bad],s.F[bad],len(T.lv[bad]),[T.size[w] for w in T.br[bad]],bits(s.S[bad])),len(A[v]),[ (T.size[w],bin(s.S[w]).count('1'),s.F[w]) for w in T.br[v]]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: D=list(e.map(job,[(k,i) for k in KINDS for i in range(cnt)]))
    for d in D:
        if not d[1]: print(d[0],'most leaves on a node',d[2],'| first thin set (size, far, leaves, branches, slots)',d[3],'| v deg',d[4],'branches (size, slots, far)',d[5])
    for lo,hi in ((0,2),(3,4),(5,6),(7,9),(10,99)):
        l=[d for d in D if lo<=d[2]<=hi];print('most leaves %d-%d: %d trees, built %.0f %%'%(lo,hi,len(l),100*sum(d[1] for d in l)/max(1,len(l))))
