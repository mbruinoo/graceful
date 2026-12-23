import sys
from share import info
for f in sys.argv[1:]:
    for l in open(f):
        if not l.startswith('NONE'): continue
        _,nm,t=l.split(); t=int(t); par,dep,u,ad=info(nm); n=len(par)
        fr=sum(1 for d in dep if d%2==0); 
        def chain(v,p):  # bare path length going away from v through p
            k=0
            while len(ad[v])==2 or v==0:
                nx=[w for w in ad[v] if w!=p]
                if len(nx)!=1: break
                p,v=v,nx[0]; k+=1
            return k
        print('n=%d t=%d f=%d dist(r,u)=%d deg r=%d deg u=%d  r-tail=%d u-nbr-degs=%s r-nbr-degs=%s'%(n,t,fr,dep[u],len(ad[0]),len(ad[u]),chain(0,-1),sorted(len(ad[w]) for w in ad[u]),sorted(len(ad[w]) for w in ad[0])))
