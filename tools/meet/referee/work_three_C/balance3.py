"""balance3.py FMAX : exact value sets of a side (sum of (edges-1)*distance from the middle, doubled) for every
(f;a1,a2,a3), f<=FMAX.  1) each statement about one side in slots_B Part 3(a);  2) for all degree data with both sides
<=FMAX: balance has no solution <=> parity property (one side all odd, other all even, m(m-1)/2 != n(n-1)/2 mod 2)."""
import sys
FM=int(sys.argv[1]);OFF=2*FM*FM
V={}
for f in range(1,FM+1):
    D={(0,0):1<<OFF}
    for i in range(f):
        x=2*i-(f-1);N={}
        sh=lambda b,k:b<<k if k>=0 else b>>-k
        for (p,q),b in D.items():
            for k,w in (((p,q),0),((p+1,q),1),((p,q+1),2)): N[k]=N.get(k,0)|sh(b,w*x)
        D=N
    for (p,q),b in D.items(): V[f,p,q]=b
has=lambda f,p,q,v:V[f,p,q]>>(OFF+2*v if v==int(v) else OFF+int(2*v))&1
bad=0;cnt=0
for (f,p,q),b in V.items():
    a1=f-p-q;cnt+=1;h=lambda x:b>>(OFF+int(2*x))&1;ok=True
    if p==f: ok=b==1<<OFF
    elif p==0:
        e=q*(f-1)%2==0; ok=h(0)==e and (e or (h(1) and h(-1)))
        m=q*(f-q)   # all steps of 2 (4 doubled) between the extremes and nothing else
        ok=ok and b==sum(1<<(OFF+2*s) for s in range(-m,m+1,2))
    elif f%2: ok=h(1) and h(-1) and h(0)==(not(a1==1 and q==1))
    elif p%2==0: ok=h(1) and h(-1)
    else: ok=h(.5) and h(-.5)
    if not ok: bad+=1;print("side statement fails",f,a1,p,q)
print("sides",cnt,"bad",bad)
for k,b in V.items():  # value sets are symmetric
    if b!=int(bin(b)[2:].zfill(2*OFF+1)[::-1],2): print("not symmetric",k);break
data=dis=0;forb={}
for f in range(1,FM+1):
  for g in range(1,f+1):
    n=f+g
    for a3 in range(0,(g-1)//2+1):
      a2=g-1-2*a3
      if a2+a3>f: continue
      for b3 in range(0,(f-1)//2+1):
        b2=f-1-2*b3
        if b2+b3>g: continue
        a1=f-a2-a3;b1=g-b2-b3;data+=1
        none=(V[f,a2,a3]&V[g,b2,b3])==0
        par=False
        for m,odd,ev in ((f,a2==0,b1==b3==0),(g,b2==0,a1==a3==0)):
            if odd and ev and (m*(m-1)//2-n*(n-1)//2)%2: par=True
        if none!=par: dis+=1;print("DISAGREE",(a1,a2,a3),(b1,b2,b3))
        if none: forb.setdefault(n,[]).append(((a1,a2,a3),(b1,b2,b3)))
print("degree data",data,"disagreements",dis);print("forbidden",forb)
