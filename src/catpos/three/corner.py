# The tight corner of case (b): v's side R has share 1/3 up to b*n nodes (R-steps leafed, O-steps bare), then share 2/3. Prints "v t word"; asserts (b).
import sys
def word(n,b):
    w="";m=0
    while m<n:
        R=len(w)%2==1; leaf = R if m<b*n else (not R)
        if n-m==1: leaf=False
        w+="1" if leaf else "0"; m+=2 if leaf else 1
    return w
def sizes(w):
    S=[0,0]
    for i,c in enumerate(w): S[i&1]+=1; S[1-(i&1)]+=c=='1'
    return S
for n in map(int,sys.argv[1:]):
  for b in (0.62,0.64,0.667,0.69,0.71,0.74,0.77):
    w=word(n,b); O,R=sizes(w); K=max(R,O); t=(R-1)//2
    c=max(c for c in range(1,len(w)) if (c-1)%2==(0 if K==R else 1) and sum(sizes(w[:c]))<=K)
    if sizes(w[:c])[1]>t: continue
    for xf in (0.04,0.08,0.12,0.16,0.2,0.25,0.3,0.35,0.4,0.5,0.7,0.95):
      v=next(i for i in range(1,len(w),2) if sum(sizes(w[:i]))>=xf*t); X=sum(sizes(w[:v]))
      if X<=max(t,17): print(v,t,w)
