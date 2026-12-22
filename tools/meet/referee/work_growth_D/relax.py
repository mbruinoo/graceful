"""Referee D, own code: my own NO answers for paths.  Unknowns: how much of each short signed cycle is used (fractions allowed); each slot
1..N is covered once; far-end use beyond 1 at a slot >= 1, or beyond 2 at slot 0, is paid 1 each.  Least payment > 0 -> no path on N+1 nodes
has all cycles <= k, wherever v sits.  The prices found are rounded to whole numbers (scale 10^7), repaired (every slot price lowered by the
worst excess per bracket) and tested exactly by walk.cpp.
usage: relax.py k N...          solve each size;  relax.py fill k lo hi out.json   every size in lo..hi (nodes): stretched prices of a
solved size are tried first, a new solve is made when the stretch does not give a NO."""
import sys,time,json,ctypes,numpy as np,highspy
from cert import largest
lib=ctypes.CDLL("/tmp/walk.so"); S=10**7
def price(k,N,a,b,tol,cap=20000):
    out=np.zeros(cap*2*k,dtype=np.int32); A=np.ascontiguousarray(a,dtype=float); B=np.ascontiguousarray(b,dtype=float)
    p=lambda x,t:x.ctypes.data_as(ctypes.POINTER(t))
    n=lib.walks(k,N,p(A,ctypes.c_double),p(B,ctypes.c_double),ctypes.c_double(tol),p(out,ctypes.c_int),cap); return out[:n*2*k].reshape(n,k,2)
def solve(k,N,start=None,r=2):
    h=highspy.Highs(); h.setOptionValue("output_flag",False); inf=highspy.kHighsInf
    for c in range(N): h.addRow(1.0,1.0,0,[],[])
    for x in range(N+1): h.addRow(-inf,float(r if x==0 else 1),0,[],[])
    for x in range(N+1): h.addCol(1.0,0.0,inf,1,[N+x],[-1.0])
    have=set()
    def add(z):
        z=tuple((int(c),int(p)) for c,p in z if c>0)
        if z in have: return 0
        have.add(z); d={}
        for c,p in z: d[c-1]=1.0; d[N+p]=d.get(N+p,0)+1.0
        h.addCol(0.0,0.0,inf,len(d),list(d),list(d.values())); return 1
    for c in range(1,N+1): add([(c,0)])
    if start is not None:
        for z in price(k,N,start[0],start[1],-0.02): add(z)
    it=0
    while True:
        h.run(); du=np.array(h.getSolution().row_dual); a,b=du[:N],du[N:]; it+=1
        if not sum(add(z) for z in price(k,N,a,b,1e-7)): return h.getInfo().objective_function_value,a,b
def whole(k,N,a,b):
    A=[int(round(x*S)) for x in a]; B=[min(0,max(-S,int(round(x*S)))) for x in b]
    for _ in range(60):
        w,l=largest(k,N,A,B)
        if w<=0: break
        d=-(-w//l); A=[x-d for x in A]
    assert largest(k,N,A,B)[0]<=0
    return sum(A)+sum(B[1:])+2*B[0],A,B
def stretch(a,b,N):
    M=len(a); f=lambda v,o,m:np.interp((np.arange(o,m+1)-.5*o)/m*M if o else np.arange(0,m+1)/m*M,(np.arange(o,M+1)-.5*o) if o else np.arange(0,M+1),v)
    return f(a,1,N),f(b,0,N)
if __name__=="__main__":
    if sys.argv[1]!="fill":
        k=int(sys.argv[1])
        for N in map(int,sys.argv[2:]):
            t=time.time(); N-=1; v,a,b=solve(k,N); T,_,_=whole(k,N,a,b)
            print(f"bound {k}, nodes {N+1}: least payment {v:.6f} (floating point); whole-number certificate {T}/{S} {'NO PATH' if T>0 else 'says nothing'}  {time.time()-t:.0f}s",flush=True)
    else:
        k,lo,hi=map(int,sys.argv[2:5]); got={}; base=None; fresh=0
        for n in range(lo,hi+1):
            N=n-1; T=0
            if base:
                a,b=stretch(*base,N); T,A,B=whole(k,N,a,b)
            if T<=0:
                v,a,b=solve(k,N,stretch(*base,N) if base else None); base=(a,b); fresh+=1; T,A,B=whole(k,N,a,b); print("solved",n,round(v,5),T,flush=True)
            got[n]=T; assert T>0,n
        print(f"bound {k}: NO PATH at every size {lo}..{hi}, {fresh} solves, least value {min(got.values())}/{S} at {min(got,key=got.get)}")
        json.dump(got,open(sys.argv[5],"w"))
