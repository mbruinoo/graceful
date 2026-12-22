"""Trees with at most 3 edges at a node, by degree data only (any two positive degree lists with sum n-1 each belong to a tree).
Is 'balance has no solution' the same as the parity property of Brinkmann et al. (each class of one parity, parities clash)?
And if balance has a solution, does one exist with a leaf strictly between the two ends of its side?   usage: degdata.py N0 N1"""
import sys
from functools import lru_cache
@lru_cache(None)
def side(f,a2,a3):
    """bitsets (offset O) of sum over inner nodes (deg-1)*(2p-f+1): all, and those with a leaf at 0<p<f-1"""
    O=2*f*f+4; d={(0,0,0):1<<O}
    for p in range(f):
        w=2*p-f+1; e={}
        for (i,j,q),b in d.items():
            for k,x in (((i,j,q or int(0<p<f-1)),0),((i+1,j,q),w),((i,j+1,q),2*w)):
                if k[0]<=a2 and k[1]<=a3 and (p+1-k[0]-k[1])<=f-a2-a3: e[k]=e.get(k,0)|(b<<x if x>=0 else b>>-x)
        d=e
    un=lambda b:frozenset(i-O for i in range(b.bit_length()) if b>>i&1)
    x,y=un(d.get((a2,a3,0),0)),un(d.get((a2,a3,1),0)); return x|y,y
if __name__=="__main__":
  for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
      c=emp=par=diff=noleaf=0; em=[]
      for f in range(1,n):
          g=n-f; ex,ey=n-1-f,n-1-g
          for a3 in range(ex//2+1):
              a2=ex-2*a3
              if a2+a3>f: continue
              for b3 in range(ey//2+1):
                  b2=ey-2*b3
                  if b2+b3>g: continue
                  c+=1; A,A1=side(f,a2,a3);B,B1=side(g,b2,b3)
                  e=not any(-x in B for x in A)
                  oneA={x for x,k in((1,f-a2-a3),(0,a2),(1,a3)) if k};oneB={x for x,k in((1,g-b2-b3),(0,b2),(1,b3)) if k}
                  pp=False
                  if len(oneA)==len(oneB)==1 and oneA!=oneB:
                      m=f if oneA=={1} else g; pp=(m*(m-1)//2-n*(n-1)//2)%2!=0
                  emp+=e;par+=pp;diff+=e!=pp
                  if not e and not(any(-x in B for x in A1) or any(-x in B1 for x in A)): noleaf+=1
      print(n,"degree data",c,"balance-empty",emp,"parity property",par,"differ",diff,"solvable but no inner leaf",noleaf,flush=True)
