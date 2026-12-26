# Words following a given curve: curve.py n x/t[,x/t..] b1 s1 b2 s2 ... ; s = share of side R. Prints "v t word" with t = (R-1)//2; asserts case (b).
import sys
n=int(sys.argv[1]); xs=[float(z) for z in sys.argv[2].split(",")]; c=list(map(float,sys.argv[3:])); seg=list(zip(c[::2],c[1::2]))
w="";m=0;r=0.0;R=0
while m<n:
    s=next((s for b,s in seg if m<b*n),seg[-1][1]); Rs=len(w)%2==1
    # leafed or bare, whichever keeps the count of R nearer to the curve; no 000
    a=lambda leaf:(R+(1 if Rs else 0)+(0 if not leaf else (0 if Rs else 1)), m+1+leaf)
    want=lambda mm: sum((min(b*n,mm)-min(p*n,mm))*q for (b,q),p in zip(seg,[0]+[b for b,_ in seg]))
    ok=[l for l in (0,1) if not (l==0 and w.endswith("00")) and m+1+l<=n] or [0]
    l=min(ok,key=lambda l:abs(a(l)[0]-want(a(l)[1]))+0.01*l)
    R,m=a(l); w+=str(l)
def sizes(w):
    S=[0,0]
    for i,c in enumerate(w): S[i&1]+=1; S[1-(i&1)]+=c=='1'
    return S
O,R=sizes(w); K=max(R,O); t=(R-1)//2; c=max(c for c in range(1,len(w)) if (c-1)%2==(0 if K==R else 1) and sum(sizes(w[:c]))<=K)
for xf in xs:
    v=next(i for i in range(1,len(w),2) if sum(sizes(w[:i]))>=xf*t)
    if sizes(w[:c])[1]<=t and sum(sizes(w[:v]))<=max(t,17): print(v,t,w)
