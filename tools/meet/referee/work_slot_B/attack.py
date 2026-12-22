"""attack on the corrected 'two free ends': random half-combs with 1..2 leaves on EVERY F node, 24..70 nodes; pairs (slot of x, depth of y) random or near the corners; exact solver. attack.py table seed seconds"""
import random,time
from ends_cp import *
rng=random.Random(int(sys.argv[2]));t0=time.time();R={'YES':0,'NO':0,'?':0,'WRONG':0};ex=[];big=0
while time.time()-t0<float(sys.argv[3]):
    f=rng.randint(0,1);k=rng.randint(10,28);st=rng.choice(['1','2','12','1112'])
    w=''.join(rng.choice(st) if i%2==f else '0' for i in range(k))
    if rng.random()<.3: h=k//2;w=''.join('0' if i%2!=f else ('1' if i<h else '2') for i in range(k))
    n=nn(w);o=side(w) if False else col(w).count(0);cy=o if k%2 else n-o
    if n>70: continue
    if rng.random()<.6: s=rng.choice([0,1,2,3,o-1,o-2,o-3]);ys=rng.choice([0,1,2,3,cy-1,cy-2,cy-3])
    else: s=rng.randrange(o);ys=rng.randrange(cy)
    if k%2: bad=ys==s or (f==1 and s+ys in(1,2*o-3))
    else: bad=(s==0 and ys==0) or (s==o-1 and ys==cy-1)
    if bad or not 0<=s<o or not 0<=ys<cy: continue
    r=ask(w,s,cy-1-ys,12);R[r]+=1;big=max(big,n if r=='YES' else 0)
    if r!='YES': ex.append((w,n,s,cy-1-ys,r))
print(R,'largest',big,ex[:6])
