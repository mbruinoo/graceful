import sys; from lp_grid import lp
from concurrent.futures import ProcessPoolExecutor
def go(a):
    T,Z,w,t=a; K=420; s=2*K+2*t+1; W=[]
    for z in Z:
        c=s*z//T
        W.append((t+1,t+w) if z==0 else (s//2-w,s//2) if 2*z==T else (c-w//2,c+w//2))
    print('fractions',[f'{z}/{T}' for z in Z],'w',w,end=' ',flush=True) if 0 else None
    import io,contextlib; b=io.StringIO()
    with contextlib.redirect_stdout(b): lp(K,t,W,Z,False,T)
    return T,Z,w,b.getvalue().split()[-1]
J=[(T,Z,w,2) for w in (12,24) for T,Z in [(4,[0,1,2]),(8,[0,1,2,4]),(8,[0,1,2,3,4]),(5,[0,1,2]),(10,[0,1,2,3,4,5]),(6,[0,1,2,3]),(7,[0,1,2,3]),(12,[0,1,2,3,4,5,6]),(9,[0,1,2,3,4])]]
with ProcessPoolExecutor(4) as ex:
    for x in ex.map(go,J): print(*x,flush=True)
