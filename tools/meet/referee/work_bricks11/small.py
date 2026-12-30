# referee A: exhaustive search over the small blocks u + letters
import itertools
from common import *
def allsol(word, umode=None):
    T=Tree(); u=T.node(); st=T.stretch(word); T.edge(u,st[0][0]); col=T.colours(); n=len(T.adj)
    order=[0];par={0:None}
    for a in order:
        for b in T.adj[a]:
            if b not in par: par[b]=a; order.append(b)
    k=[col.count(0),col.count(1)]; x=st[-1][0]
    found={}
    def exists(fix):
        pl=[None]*n; used=[[False]*k[0],[False]*k[1]]; sums=[False]*n
        def go(i):
            if i==n: return True
            v=order[i]; c=col[v]
            rng=[fix[v]] if v in fix else range(k[c])
            for p in rng:
                if used[c][p]: continue
                pa=par[v]
                if pa is not None:
                    s=p+pl[pa]
                    if sums[s]: continue
                    sums[s]=True
                used[c][p]=True; pl[v]=p
                if go(i+1): 
                    return True
                used[c][p]=False
                if pa is not None: sums[s]=False
            return False
        if go(0):
            assert check_alpha(T,col,pl); return True
        return False
    res=[]
    for d in range(k[0]):
        for dl in range(k[col[x]]):
            fx={u:d, x:k[col[x]]-1-dl}
            if exists(fx): res.append((d,dl))
    return res,k
if __name__=="__main__":
    for w in 'dgij':
        r,k=allsol(w); print('u+'+w,'n=',1+SIZE[w],'sides',k,'(u place, x depth):',r)
    print('two letters')
    for a in 'dgij':
        for b in 'dgij':
            r,k=allsol(a+b); us=sorted({d for d,_ in r})
            print(a+b,k,'u places',us,'x depth at u=3',[dl for d,dl in r if d==3],'at u=4',[dl for d,dl in r if d==4],flush=True)
