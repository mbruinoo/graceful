import sys, random
sys.path.insert(0,'.')
from rows import *
from bases import *
random.seed(3)
# negative control for checker: swap two leaves of different hubs (valid labels, lengths usually broken)
rej=tot=0
for J in [5,9,10,14]:
    st=base(J,2) if J%4!=2 or J>=10 else None
    for _ in range(100):
        s=[(a,b,list(l)) for a,b,l in st]
        i,j=random.sample(range(J),2)
        x=random.randrange(len(s[i][2])); y=random.randrange(len(s[j][2]))
        s[i][2][x],s[j][2][y]=s[j][2][y],s[i][2][x]
        tot+=1
        if check(s) is not None: rej+=1
print('checker negative control: rejected',rej,'of',tot)
# non-growth but graceful example: swap mid-hub roles? take a valid tree & reflect labels (centre no longer at 0) -> should fail root growth? skip
# Prop 1(ii): seams with q>0 : insertion at ineligible hub gives non-growth
cnt=0; ok_growth=0
for J in range(3,30):
  for M in (1,2,3):
    try: st=base(J,M)
    except Exception: continue
    if st is None: continue
    for (p,tau,c,q) in seams(st):
        if q==0: continue
        # hubs with mid<=p
        hs=[i for i,(mid,h,l) in enumerate(st) if mid<=p]
        if not hs: continue
        # attempt: add one leaf at a hub with mid<=p -> k=1 : pi-sigma=0 so shift must be 0: need hub-c==0
        # try a row of two: hubs i (mid<=p) and some j with opposite shift
        for i in hs:
            for j in range(J):
                if i==j: continue
                si=st[i][1]-c; sj=st[j][1]-c
                if si==-sj and si!=0 and abs(si)==1:
                    # k=2 : rho=[2,1] jumps +1,-1 : hub with shift +1 gets position1
                    a,b=(i,j) if si==1 else (j,i)
                    rho=[2,1]
                    k=2; new=[]
                    for idx,(mid,hub,lv) in enumerate(st):
                        up=lambda z: z+k if z>p else z
                        add=[]
                        if idx==a: add=[p+2]
                        if idx==b: add=[p+1]
                        new.append((up(mid),hub,[up(l) for l in lv]+add))
                    cnt+=1
                    if check(new) is None: ok_growth+=1
print('Prop1(ii) probes: ineligible-hub insertions tried',cnt,'still growth',ok_growth)
