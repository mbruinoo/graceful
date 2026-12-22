# thin.py n count kinds : the lowest branches whose slot set is empty or under a third, with their pictures (names), to see which local shape stops the rules
from slots import *
from models import gen,KINDS
from concurrent.futures import ProcessPoolExecutor
n,cnt=int(sys.argv[1]),int(sys.argv[2]);ks=sys.argv[3:] or KINDS
def job(a):
    k,i=a;r=random.Random(k+str(n)+'x'+str(i));A,v=gen(k,n,r);T=mk(A,v);s=Slots(T);R=[]
    for u in T.order:
        if u!=v and not s.S[u] and all(s.S[w] for w in T.ch[u]): R.append((T.size[u],s.F[u],s.N[u],len(T.lv[u]),[(T.size[w],bin(s.S[w]).count('1'),s.F[w]) for w in T.br[u]],name(A,u,T.par[u])))
    return k,R
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: D=list(e.map(job,[(k,i) for k in ks for i in range(cnt)]))
    X=sorted((x for k,R in D for x in R),key=lambda x:x[0]);print(len(X),'lowest empty sets in',len(D),'trees')
    for x in X[:14]+X[14::max(1,len(X)//14)]: print('size %d far %d near %d leaves %d branches(size,slots,far) %s'%x[:5],x[5] if x[0]<32 else '')
