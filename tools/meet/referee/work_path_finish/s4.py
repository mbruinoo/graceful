import numpy as np, random
from chk2 import *
random.seed(5); R=np.random.default_rng(5)
def run(h,trials,npairs=150,k=40):
    N,H0,good=mk(h); T=np.arange(1,N//8+1)
    mlo,mhi=3*N//8,5*N//8; z8=N//8
    Z8=np.arange(4*h,z8+1); Z8=Z8[good(Z8)]
    num=lambda v:(v>=0)&(v<=N); slot=lambda v:(v>=h)&(v<=N-h)
    def lists(kind,par,mode):
        lo,hi={'s':(h,N-h),'n':(0,N),'l':(4*h,H0)}[kind]
        if mode=='random': c=range(lo,hi+1)
        elif mode=='ends': c=list(range(lo,lo+6*h+80))+list(range(hi-6*h-80,hi+1))
        elif mode=='middle': c=range(N//2-6*h-80,min(hi,N//2+6*h+80))
        elif mode=='oneres': c=[v for v in range(lo,hi+1) if v%(8*h) in (lo%(8*h),(lo+1)%(8*h))]
        else: c=None
        if mode=='spread':   # residues mod 8h evenly spaced: bad sets of g cover the circle
            c=[]
            for i in range(k):
                v=lo+(int(i*8*h/k))%(8*h)+8*h*random.randrange(0,(hi-lo)//(8*h)-1)
                c.append(v)
        c=[v for v in c if v%2==par and lo<=v<=hi and (kind!='l' or good(v))]
        return random.sample(c,min(k,len(c)))
    out={}
    for kind in 'lsn':
        for mode in ['random','ends','middle','oneres','spread']:
            worst=1.0; wm=1.0; lens=0
            for _ in range(trials):
                par=random.randrange(2)
                V=np.array(lists(kind,par,mode))
                if len(V)==0: continue
                lens=max(lens,len(V)); p1=random.randrange(2); p2=(par+p1)%2   # sum even
                def draw(lo,hi,p): x=R.integers(lo,hi+1,npairs); return x+((x%2)!=p)
                if kind=='l':
                    a=draw(mlo,mhi-1,p1); y=draw(mlo,mhi-1,p2)
                    a=a[:,None]; y=y[:,None]; z=V[None,:]; neg=np.zeros(z.shape,bool)
                else:
                    zc=Z8[Z8%2==p2]
                    if len(zc)==0: continue
                    z=R.choice(zc,npairs)[:,None]
                    m=draw(mlo,mhi-1,p1)[:,None]
                    if kind=='s': y=m; a=V[None,:]; neg=np.zeros(a.shape,bool)
                    else: a=m; y=V[None,:]; neg=(y<N//2)
                a,y,z,neg=np.broadcast_arrays(a,y,z,neg)
                a1=(a+y-z)//2; y2=(a+y+z)//2; g=(z-y+a)//2
                assert ((a+y+z)%2==0).all()
                base=slot(a)&num(y)&slot(a1)&num(y2)&(a1!=a)&(y2!=y)
                if kind!='l': base&=good(z)
                sh=np.zeros(a.shape)
                for j in range(a.shape[1]):
                    t=np.where(neg[:,j:j+1],-T[None,:],T[None,:])
                    ok=num(a1[:,j:j+1]-t)&slot(y[:,j:j+1]-t)&good(np.abs(t))&good(np.abs(g[:,j:j+1]+t))&(t!=-g[:,j:j+1])
                    sh[:,j]=ok.sum(1)/len(T)*base[:,j]
                mn=sh.min(1)
                thr=1/8000
                worst=min(worst,(mn>=thr).mean()); wm=min(wm,sh[base].min())
            out[kind,mode]=(lens,round(float(worst),3),round(float(wm),5))
    return out
for h,tr in ((5,8),(13,5),(50,2)):
    for key,v in run(h,tr).items(): print('S4 h',h,key,'len %d, worst share of pairs good for all %.3f, min t-share %.5f'%v if False else v,flush=True)
