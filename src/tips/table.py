# table.py T tip t0 t1 out : one filling of block (K,t) for each t and each K mod T, made of nested pairs and a patch in windows at the fractions z/T of s = 2K+2t+1.
# tip = 1: a tip y near s/3 comes off alone.  JSON lines: t, K, T, zones, windows, tip, legs.
import sys,json,os; from cp import fill
from concurrent.futures import ProcessPoolExecutor,as_completed
WS=eval(os.environ.get('WS','(6,8,12)')); LO=int(os.environ.get('LO','0')); LIM=float(os.environ.get('LIM','25'))
def go(a):
    T,tip,t,r=a
    for w in WS:
        K=T*(4*t+3*w+2*LO)//4+T; K+=(r-K)%T; s=2*K+2*t+1; q=s//3; Z=list(range(T//2+1)); W=[]
        for z in Z:
            c=s*z//T; W.append((t+1,2*t+w+LO) if z==0 else (s//2-w-t//2,s//2) if 2*z==T else (c-w//2,c+w//2))
        if any(W[i][1]>=W[i+1][0] for i in range(len(W)-1)): continue
        ys=[(y,d) for y in range(q-1,q+3) for d in range(y-2,y+3) if y%2 or d%2] if tip else [None]
        if tip and s%3==0: ys=[(q,q)]
        for yd in ys:
            f=fill(K,t,W,yd,limit=LIM,nocentretop=False,zones=Z,T=T)
            if f: return dict(t=t,K=K,T=T,zones=Z,windows=W,tip=yd,legs=f)
    return dict(t=t,K=K,T=T,fail=1)
if __name__=='__main__':
    T,tip,t0,t1=map(int,sys.argv[1:5])
    with ProcessPoolExecutor(4) as ex, open(sys.argv[5],'a') as o:
        for g in as_completed([ex.submit(go,(T,tip,t,r)) for t in range(t0,t1+1) for r in (eval(sys.argv[6]) if len(sys.argv)>6 else range(T))]):
            x=g.result(); o.write(json.dumps(x,separators=(',',':'))+'\n'); o.flush(); print(x['t'],x['K'],'FAIL' if 'fail' in x else len(x['legs']),end='; ',flush=True)
