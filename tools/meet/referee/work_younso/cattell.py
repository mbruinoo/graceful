"""Endpoint statement used in 2612.01478v1 p.6: in a path on n nodes with a throat, the depths of the two ends add to ceil(n/2)-1, and every depth 0..ceil(n/2)-1 occurs at a chosen end, except possibly the midpoint when n = 1 mod 4. All throat lines of paths."""
import sys
def ends(n):
    S=set(); ok=True
    for h in {n//2,n-n//2}:
        # walk alternating sides; index = distance to throat - 1; lengths = i+j+1
        lo,hi=h,n-h
        def go(v,k,used,ln,first,vis):
            nonlocal ok
            if k==n: S.add((first,v[1])); return
            s=1-v[0]
            for j in range((lo,hi)[s]):
                b=1<<(j+(s*20)); l=v[1]+j+1
                if vis&b or ln>>l&1: continue
                go((s,j),k+1,used,ln|1<<l,first,vis|b)
        for s in (0,1):
            for i in range((lo,hi)[s]): go((s,i),1,0,0,i,1<<(i+s*20))
    return S
for n in range(2,int(sys.argv[1])+1):
    S=ends(n); m=(n+1)//2-1
    print(n,"sum always",m,all(a+b==m for a,b in S),"missing depths",[i for i in range(m+1) if i not in {a for a,b in S}])
