import numpy as np, random
from chk2 import *
random.seed(int(3))
def odd(lo,hi): 
    lo+= (lo%2==0); return np.arange(lo,hi+1,2)
def run(h,trials):
    N,H0,good=mk(h)
    slot=lambda v:(v>=h)&(v<=N-h); num=lambda v:(v>=0)&(v<=N); K={'s':slot,'n':num,'l':good}
    mid=odd(3*N//8,5*N//8)
    nm=lambda u: odd(3*N//8,N//2) if u<=N//2 else odd(N//2,5*N//8)
    def givens(k):
        lo,hi={'s':(h,N-h),'n':(0,N),'l':(4*h,H0)}[k]
        base=[lo,lo+1,lo+2,hi,hi-1,hi-2*h,N//2-1,N//2,N//2+1,3*N//8,5*N//8,H0-2*h+1]
        base+=[random.randrange(lo,hi+1) for _ in range(40)]
        base+=[x for x in [4*h*m+rr for m in (1,60,124,187) for rr in (1,h+1,2*h-1,2*h+1,3*h+1,4*h-1)]]
        out=[x for x in set(base) if x%2==1 and lo<=x<=hi and (k!='l' or good(x))]
        return out
    res={}
    for kinds in ['ss','sn','sl','ll','nn','nl']:
        U=givens(kinds[0]);V=givens(kinds[1]);worst=(9,None)
        ex = kinds in('nn','nl')
        base={'ss':'ss','sn':'sn','sl':'sl','ll':'ll','nn':'ss','nl':'sl'}[kinds]
        S,Nn=(num,slot) if ex else (slot,num)   # exchanged rows swap slot/number
        for _ in range(trials):
            u=random.choice(U);v=random.choice(V)
            if u==v and kinds[0]==kinds[1]: continue
            if base=='ss':
                P=nm(u); Q=odd(1,N//8); p,q=np.meshgrid(P,Q,sparse=True)
                e=p+q; f=np.abs(u-p); f2=v+q if v<=N//2 else v-q
                ok=Nn(p)&good(q)&S(e)&good(f)&Nn(f2)
            elif base=='sn':
                p,q=np.meshgrid(nm(u),nm(v),sparse=True)
                # p number, q slot (swap for u number)
                ok=num(p)&slot(q)&good(np.abs(p-q))&good(np.abs(u-p))&good(np.abs(v-q))
            elif base=='sl':
                p,q=np.meshgrid(nm(u),mid,sparse=True)
                f2=np.where(q<=N//2,q+v,q-v)
                ok=Nn(p)&S(q)&good(np.abs(p-q))&good(np.abs(u-p))&Nn(f2)
            else:
                p,q=np.meshgrid(mid,mid,sparse=True)
                f=np.where(p<=N//2,p+u,p-u); f2=np.where(q<=N//2,q+v,q-v)
                ok=slot(p)&num(q)&good(np.abs(p-q))&num(f)&slot(f2)
            sh=ok.mean()
            if sh<worst[0]: worst=(sh,(u,v))
        res[kinds]=(round(float(worst[0]),4),tuple(int(x) for x in worst[1]))
    return res
for h,t in ((5,1500),(13,400),(50,60)):
    print('S3 h',h,run(h,t),flush=True)
