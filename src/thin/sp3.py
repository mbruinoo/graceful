# sp3.py N [K]: all spiders with K (default 3) legs of >= 1 edges on N dots, longest leg last
import sys
from spid import sp
def parts(r,k,m):
    if k==1:
        if r>=m: yield (r,)
        return
    for a in range(m,r//k+1):
        for q in parts(r-a,k-1,a): yield (a,)+q
if __name__=='__main__':
    n=int(sys.argv[1]);k=int(sys.argv[2]) if len(sys.argv)>2 else 3
    for p in parts(n-1,k,1): print(sp(p))
