"""Referee D, own code. Reads the certificates of cycle_A (json) and cycle_B (txt) and tests them in whole numbers with walk.cpp.
usage: cert.py files..."""
import ctypes,json,sys,numpy as np
from fractions import Fraction as F
lib=ctypes.CDLL("/tmp/walk.so"); lib.largest.restype=ctypes.c_int64
def largest(k,N,a,b,mode=0):
    A=(ctypes.c_int64*N)(*map(int,a)); B=(ctypes.c_int64*(N+1))(*map(int,b)); l=ctypes.c_int()
    return lib.largest(k,N,A,B,mode,ctypes.byref(l)),l.value
def exact(k,N,S,a,b,r=2):     # least total of (children too many): slots >=1 allow 1, slot 0 allows r.   ( = leaves - 2 for a tree when r=2)
    assert len(a)==N and len(b)==N+1 and all(-S<=x<=0 for x in b)
    w,_=largest(k,N,a,b); assert w<=0,w
    return F(int(sum(a))+int(sum(b[1:]))+r*int(b[0]),S)
if __name__=="__main__":
    for f in sys.argv[1:]:
        if f.endswith(".txt"):
            t=list(map(int,open(f).read().split())); k,r,N=t[:3]; h=t[3:3+N]; g=t[3+N:]; assert len(g)==N+1
            v=exact(k,N,max(max(g),1),[-x for x in h],[-x for x in g],r); print(f"{f}: bound {k}, deg v = {r}, nodes {N+1}: children too many >= {float(v):.4f}  {'NO LINE' if v>0 else '?'}"); continue
        z=json.load(open(f)); k,N,S,a,b=(z[x] for x in("k","N","S","a","b"))
        if z["mode"]=="exact":
            v=exact(k,N,S,a,b); print(f"{f}: bound {k}, nodes {N+1}: leaves-2 >= {float(v):.4f}  {'NO PATH' if v>0 else '?'}"); continue
        assert all(-S<=x<=0 for x in b[1:]); w,_=largest(k,N,a,b,1); assert w<=0,w
        g=np.array(a,dtype=object)+np.array(b[1:],dtype=object); tot=int(sum(g)); var=int(sum(abs(g[i+1]-g[i]) for i in range(N-1)))
        # G(M)=sum_{x=1..M} g(ceil(xN/M)); leaves >= G(M)/S for M=n-1; |G(M)-M tot/N| <= var
        G=lambda M:int(sum(g[(x*N+M-1)//M-1] for x in range(1,M+1)))
        def first(l):     # from this n on, every tree with at most l leaves fails, by the tail bound alone
            M=1
            while F(M*tot,N)-var<=l*S: M+=1
            return M+1
        T=first(2); last=max(M for M in range(1,T) if G(M)<=2*S)
        print(f"{f}: bound {k}, all sizes: leaves >= {tot/N/S:.6f}(n-1) - {var/S:.3f}; <=3 leaves fail from n={first(3)}, <=10 from n={first(10)}; paths fail from n={last+2} (sizes to {T} by exact sums)")
        c=F(tot,N*S); print("   leaf every q-th spine node fails (large n) from q =",next(q for q in range(1,999) if F(1,q+1)<c))
