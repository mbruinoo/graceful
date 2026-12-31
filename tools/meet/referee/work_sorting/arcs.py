"""Lengths of upper arcs under Lemma 13 rows, by arithmetic: fan arcs measured in a built fan (k<=6) or 2,4,..; a row costs K=20k^2+2 stages.
s = w-1 (the worst residue), few leaves. arc length at the end = C + 2*h. Compares the longest arc with the upper height h (page: every arc O(h))."""
from weave import *
for k in (5,6):
    L=b8.Lines(k);b8.B=B;b=B(L,0);b.tok[b.q]=b.end(0,'z');b.mark['z']=(b.side,b.A[b.side]+b.q);b.pad(2);A,_=pieces(b);v=sorted(A.values())
    print('fan w=%d: arcs %d, lengths min %d median %d max %d (/w %.2f)'%(L.w,len(v),v[0],v[len(v)//2],v[-1],v[-1]/L.w))
    fan_frac=[x/L.w for x in v]
def sim(k,mode):
    w=3**k;q=w//2;K=20*k*k+2;s=w-1;cs=[];rest=s
    for j in range(k-4,-1,-1): c=rest//3**j;rest-=c*3**j;cs+=[j]*c
    if mode=='W3.3 two shortest': cs=[0]*s
    h=2*q
    # arcs as C with length C+2h ; fan arcs as measured (same shape for every w)
    n=len(fan_frac);arcs=[fan_frac[i*n//q]*w-2*h for i in range(q)]
    import heapq,random
    R=random.Random(1);merged=None;pool=arcs
    if mode=='W3.3 two shortest': heapq.heapify(pool)
    for j in cs:
        g=3**j;h+=K+2
        if mode=='W3.3 two shortest':
            x=heapq.heappop(pool);y=heapq.heappop(pool);heapq.heappush(pool,x+y+2*h);heapq.heappush(pool,-2*h);continue
        take=g+1 if merged is None or mode!='chain' else g
        new=merged if mode=='chain' and merged is not None else 0
        for t in range(take):
            i=R.randrange(len(pool));pool[i],pool[-1]=pool[-1],pool[i];x=pool.pop()
            new=x if t==0 and (merged is None or mode!='chain') else new+x+2*h
        if mode=='chain': merged=new
        else: pool.append(new)
        pool+= [-2*h]*g
    if mode=='chain': pool.append(merged)
    mx=max(pool)+2*h
    print('k=%d w=%d %-18s h=%d longest arc %d = %.1f h = %.0f w'%(k,w,mode,h,mx,mx/h,mx/w))
for k in range(5,12):
    for mode in('chain','each merge random','W3.3 two shortest'): sim(k,mode)
