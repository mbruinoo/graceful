"""LEAFY.md section 4: the taper.  Units U.  Beyond t0 only first-order quantities: m(x,y) = density of leaf edges, parent at distance x from one end, leaf at distance y from the other.
leaf share l(y)=sum_x m, sent out e(x)=sum_y m = r+12 s(x), s>=0, s=0 from t1 on; places: l(t)+s(t)=L(2t), L(z)=2 sum_{x+y=z} m (inner edges sit near the mirror line).
At t0: leaf edges with parent below t0, leaf at or above t0 and place below 2 t0 have total (9+2h)/4, h = stars before t0.  Beyond T1: a fixed strip law, e=l=r.
usage: leafy_taper.py r t0 step t1 T1 R"""
import sys,numpy as np,time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def run(r,t0,st,t1,T1,R,cap=.4):
    # cells of st units; index i: [i st,(i+1) st)
    a0,a1,b,q=[int(round(z/st)) for z in(t0,t1,T1,R)];idx={};er=[];ec=[];ed=[];eb=[]
    v=lambda *k:idx.setdefault(k,len(idx))
    def m(x,y):
        if x<0 or y<0 or abs(x-y)>q: return None
        if x+y>=2*b: return v('w',y-x)
        return v('m',x,y) if y>=a0 or x>=a0 else None
    def row(it,rhs):
        for k,c in it:
            if k is not None: er.append(len(eb));ec.append(k);ed.append(c)
        eb.append(rhs)
    top=b+q+1
    for t in range(a0,top):
        L=[(m(x,t),1.) for x in range(max(0,t-q),t+q+1)]
        E=[(m(t,y),1.) for y in range(max(0,t-q),t+q+1)]
        s=v('s',t) if t<a1 else None
        row(E+[(s,-12.)],r)
        pl=[(m(x,2*t+d-x),-1. if d==0 else -.5) for d in(-1,0,1) for x in range(0,2*t+d+1)]
        row(L+[(s,1.)]+pl,0.)
    row([(m(x,y),float(st)) for x in range(a0) for y in range(a0,2*a0-x)],9/4)
    er+=[len(eb)-1];ec+=[v('h')];ed+=[-.5]                       # h = stars before t0, both ends together, is unknown
    ur=[];uc=[];ud=[]                                          # and they can send out at most 6 h per end
    for x in range(a0):
        for y in range(a0,x+q+1):
            k=m(x,y)
            if k is not None: ur.append(0);uc.append(k);ud.append(float(st))
    ur.append(0);uc.append(v('h'));ud.append(-6.)
    n=len(idx);A=coo_matrix((ed,(er,ec)),shape=(len(eb),n)).tocsr();c=np.zeros(n)
    for k,j in idx.items():
        if k[0]=='s': c[j]=2*st
    c[idx['h',]]=1
    B=coo_matrix((ud,(ur,uc)),shape=(1,n)).tocsr();bd=[(0,cap)]*n;bd[idx['h',]]=(0,12)
    t_=time.time();res=linprog(c,A_ub=B,b_ub=[r*t0],A_eq=A,b_eq=eb,bounds=bd,method='highs',options=dict(time_limit=100))
    out=dict(r=r,t0=t0,step=st,t1=t1,T1=T1,R=R,unknowns=n,status=res.status,time=round(time.time()-t_))
    if res.status==0:
        x=res.x;out['stars before t0, both ends']=round(float(x[idx['h',]]),3);out['stars beyond t0, one end']=round(float(sum(x[j] for k,j in idx.items() if k[0]=='s')*st),3)
        out['leaf share at']={round(t*st):round(float(sum(x[idx['m',u,t]] for u in range(max(0,t-q),t+q+1) if ('m',u,t) in idx)),4) for t in(a0,2*a0,3*a0,4*a0) if t<b}
    print(out,flush=True)
if __name__=='__main__':
    if len(sys.argv)>1: run(*map(float,sys.argv[1:]))
    else:
        for th,ka in((.3,.5),(.25,.3),(.3,.4),(.35,.6)): print('power law: theta',th,'kappa',ka,'left side %.4f  right side %.4f'%((1-th)**-ka+th**-ka/12,2**ka))
        for A in((.1,60,4,160,320,160),(.05,60,6,320,600,320),(.05,60,6,60,600,320),(.02,60,15,900,1500,900),(.02,60,15,60,1500,900)): run(*A)
