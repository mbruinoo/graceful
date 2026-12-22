# truth.py n count : slot sets from the rules against the exact ones, for random rooted branches on n (13 or 14) nodes
from slots import *; import slots
from models import gen,KINDS
from concurrent.futures import ProcessPoolExecutor
n,cnt=int(sys.argv[1]),int(sys.argv[2])
def job(a):
    k,i=a;r=random.Random(k+str(i));A,_=gen(k,n,r);v=r.randrange(n);T=mk(A,v);s=Slots(T);T.v=-1;X,Y=s.branch(v,T.ch[v]);N=s.table(v,T.ch[v]);P=s.par(N);far=s.far(T.ch[v]);ex=0;slots.LIM=3*10**7
    for t in range((far+1)//2):
        m,_=profile(P,t,1)
        if m: ex|=1<<t|1<<(far-1-t)
    return k,far,bin(ex).count('1'),bin(X&ex).count('1'),X&~ex,name(A,v),bits(ex),bits(X)
with ProcessPoolExecutor(4) as e: D=list(e.map(job,[(k,i) for k in KINDS for i in range(cnt)]))
for k in KINDS:
    l=[d for d in D if d[0]==k];print('%-12s slots %5d  exist %5.1f %%  found by rules %5.1f %% of those   beyond exact: %d'%(k,sum(d[1] for d in l),100*sum(d[2] for d in l)/sum(d[1] for d in l),100*sum(d[3] for d in l)/sum(d[2] for d in l),sum(d[4]>0 for d in l)))
for d in sorted((d for d in D if d[2]-d[3]>1),key=lambda d:d[3]-d[2])[:12]: print(d[0],d[5],'exact',d[6],'rules',d[7],'far',d[1])
