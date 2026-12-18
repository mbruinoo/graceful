# The author's shrink procedure as a random walk on big trees (suggested via the efficiency session, 18 Dec).
# Start: loose all-different placement.  Step: move one dot to a free slot, all brackets stay different, line does not
# grow.  If no shortening for PATIENCE accepted-or-rejected tries, allow one move that lengthens the line by one slot.
#   python3 walk.py N TREES STEPS [PATIENCE]     prints, per tree: final span / m, lifts used, steps
import sys,random
n,TR,STEPS=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); PAT=int(sys.argv[4]) if len(sys.argv)>4 else 20000
random.seed(5); m=n-1
for tr in range(TR):
    par=[-1]+[random.randrange(i) for i in range(1,n)]; adj=[[] for _ in range(n)]
    for v in range(1,n): adj[v].append(par[v]); adj[par[v]].append(v)
    p=[0]*n; used=set(); occ={0}; x=0
    for v in range(1,n):                       # loose start: each new dot far enough right for a fresh length
        x+=1
        while abs(x-p[par[v]]) in used: x+=1
        p[v]=x; used.add(x-p[par[v]]); occ.add(x)
    start=max(p); lifts=0; since=0; best=start; t=0
    while t<STEPS:
        t+=1; lo,hi=min(p),max(p)
        if hi-lo==m: break
        if random.random()<0.5: v=p.index(lo if random.random()<0.5 else hi)
        else: v=random.randrange(n)
        allow=1 if since>PAT else 0
        tgt=random.randint(lo-allow,hi+allow)
        if tgt in occ: since+=1; continue
        old=[abs(p[v]-p[w]) for w in adj[v]]; new=[abs(tgt-p[w]) for w in adj[v]]
        if len(set(new))<len(new): since+=1; continue
        rest=used-set(old)
        if any(d in rest for d in new): since+=1; continue
        q=p[v]; occ.discard(q); p[v]=tgt; nl,nh=min(p),max(p)
        if nh-nl>hi-lo+allow or (nh-nl>hi-lo and not (tgt<lo or tgt>hi)):
            p[v]=q; occ.add(q); since+=1; continue
        occ.add(tgt); used=rest|set(new)
        if nh-nl>hi-lo: lifts+=1; since=0
        elif nh-nl<hi-lo:
            if nh-nl<best: best=nh-nl; since=0
        else: since+=1
    sp=max(p)-min(p)
    print('n=%d tree %d: start span %d, final span %d (m=%d, ratio %.2f), best %d, lifts %d, steps %d'%(n,tr,start,sp,m,sp/m,best,lifts,t),flush=True)
