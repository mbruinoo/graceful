# hubs with 3 or 4 half-comb arms (leaves at even distance from the hub), and trees grown by hanging long arms anywhere.  t2.py seed seconds maxlen
from build import *
import time
from collections import Counter
load('rings1_12.txt');random.seed(int(sys.argv[1]));T=float(sys.argv[2]);M=int(sys.argv[3]);C=Counter();big=0
cnt=lambda w:(sum(1 for c in cols(w) if c==0),sum(cols(w)))   # (o,c): nodes of the colour of x_1, of the colour of the hub
def arm(k,least):
    while 1:
        p=random.choice([.05,.1,.3,.5,.9,1]);w=''.join('1' if i%2 and random.random()<p else '0' for i in range(random.randint(12,k)))
        if w.count('1')>=least: return w
t=time.time()
while time.time()-t<T/2:
    r=random.random();A=[arm(M,6) for _ in range(random.choice([3,4]))]
    if r<.3: A=[A[0]]*len(A)          # equal arms
    elif r<.5: A=[w[:min(map(len,A))] if w[:min(map(len,A))].count('1')>=6 else w for w in A]
    A=[A[0]]+sorted(A[1:],key=lambda w:cnt(w)[1]);v=random.choice('01');ok=False
    for t0 in range(6):                # depth of the hub after the first arm
        w=v+A[0];f=cnt(w)[0];H=Tree(w,f-1-t0)
        if not H.ok: continue
        assert H.depth(0)[1]==t0
        if all(H.hang(0,a) for a in A[1:-1]):
            z=H.last(0,A[-1])
            if z: ok=True;assert check(*z);big=max(big,len(z[0]));break
    C[len(A),'arms',ok]+=1;C['t0',t0]+=1
    if not ok: print(A)
while time.time()-t<T:
    H=Tree(arm(20,0)+'0',0);C['grown']+=0
    if not H.ok: continue
    for j in range(3):
        v=random.randrange(H.n);d=H.depth(v)[1];w=arm(max(13,4*d+12),0)
        while cnt(w)[0]<=d+1: w=arm(max(13,4*d+30),0)
        if nodes(w)<14: continue
        r=H.hang(v,w);mid=2*d==cnt(w)[0]-1;C['hang',r,'mid' if mid else '']+=1
        if not r: assert mid
    assert check(H.order(),H.Ed);C['grown trees']+=1;big=max(big,H.n)
print(dict(C),'largest',big)
