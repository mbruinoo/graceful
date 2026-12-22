import sys,json,numpy as np
from certify import maxwalk
f,k,N,mode,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
z=np.load(f); S=10**6; b=np.clip(np.round(z["b"]*S),-S,0).astype(np.int64); a=np.floor(z["a"]*S).astype(np.int64)
M=a.copy()
for it in range(60):
    w=maxwalk(k,N,a,b,mode)
    if w<=0: break
    a-= max(1,-(-w//k))
if mode=="fuzzy": b[0]=0
json.dump(dict(k=k,N=N,S=S,mode=mode,a=a.tolist(),b=b.tolist()),open(out,"w"),separators=(",",":"))
