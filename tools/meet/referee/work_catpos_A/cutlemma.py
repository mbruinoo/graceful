# Random and exhaustive test of "a cut exists" exactly as worded, at sizes >= 2 n0 + 6 + 3 beta. Also smallest margins seen.
import random,sys
def grow(B,N,rng):
    while True:
        w=[];n=0;p=lo=hi=0;r=[0,0];ok=True
        while n<N:
            o=[]
            for b in ((0,1) if n+2<=N else (0,)):
                if r[b]+1>(2 if b==0 else 3): continue
                q=p+((1 if len(w)%2==0 else -1) if b==0 else 0)
                if max(hi,q)-min(lo,q)>B: continue
                o.append(b)
            if not o: ok=False;break
            b=rng.choices(o,[bias if x else 1-bias for x in o])[0]
            if b==0:p+=1 if len(w)%2==0 else -1;lo=min(lo,p);hi=max(hi,p)
            r[b]+=1;r[1-b]=0;w.append(b);n+=1+b
        if ok:return w
def sides(w,a,b):
    s=[0,0]
    for i in range(a,b):
        s[i&1]+=1
        if w[i]:s[1-(i&1)]+=1
    return s
rng=random.Random(5);res={}
for B in map(int,sys.argv[1:2]):
    j=B+3
    for n0 in {3*B+6,3*B+7,{1:17,2:21}.get(B,3*B+9)}:
        lowN=2*n0+6+3*B;mn=10**9;md=-99;fails=0;cnt=0
        for trial in range(int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[1]=="1" else 120):
            bias=rng.choice([.4,.5,.6]);N=lowN+rng.choice([0,0,0,1,2,3,rng.randrange(60)])
            w=grow(B,N,rng);L=len(w);pre=[sides(w,0,c) for c in range(L+1)];T=pre[L]
            for i in range(L):
              for R in ({i&1,1-(i&1)} if w[i] else {i&1}):
                D=[2*pre[c][R]-T[R] for c in range(L+1)];c0=max(c for c in range(L+1) if D[c]<=0)
                c=c0 if i>c0 else c0+1 if i<c0 else c0-1
                x=pre[c];y=[T[0]-x[0],T[1]-x[1]];P=(c-1)&1;Q=1-P
                if i>=c: ok=i>c>=2 and x[R]<=y[R];g=y[Q]-x[P]
                else: ok=c>=i+2 and c<=L-2 and x[R]>=y[R];g=x[P]-y[Q]
                m=min(sum(x),sum(y));ok=ok and g<=j and min(x+y)>=j and m>=n0
                cnt+=1;fails+=not ok;mn=min(mn,m-n0);md=max(md,g)
        print(f"beta={B} n0={n0} sizes from {lowN}: {cnt} (word,node) pairs, failures {fails}; least slack in piece size {mn}; largest difference {md} (allowed {j})")
