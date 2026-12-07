"""symloop frame (loop z with z, 2z inside the X range) at k = 6m+1, structured search."""
import sys
from genframe import gsearch
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
    k=6*m+1; t=3*m; res=[]
    for z in range(m+1,(m+t+2)//2+1):
        X=[x for x in range(m+1,m+t+3) if x not in (z,2*z)]
        r=gsearch(X,3*t,set(),want=1,slack=int(sys.argv[3]))
        if r: res.append((z,r[0]['n'],r[0]['s'],r[0]['h'],r[0]['c0'],r[0]['G']))
    print(m,k,res,flush=True)
