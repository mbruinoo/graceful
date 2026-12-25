"""Short X in the limit with EVERY mode of the orders L0, L1, L2, L4 (each long piece: one end extreme, the other at least mu from that extreme; both sides at each cut). t = 1, R = 2 (worst: R - t = t).
modes.py SECONDS [xmax]: climbs for the least room; prints curve and mode. Own code, no table of the text used."""
import sys,time,random
from short_y import mk,rnd,mut,S
def room(a,b,O,N):
    X=(b,a); T=O(2-b); h=1-b; best=(-9,'')
    def P(r0,r1): return (r1-r0, O(r1)-O(r0))                     # nodes on R, O of a stretch
    def ends(m,D,f):
        """long piece m, first step on side f at depth D (or 0 = extreme): yields (slack, side of last, depth of last)"""
        mu=S*(m[0]+m[1])
        for l in (0,1):
            yield (min(D-mu,m[f]-D),l,0.,'d')                     # last at depth 0, first at depth >= mu
            yield (min(m[f]-D-mu,D),l,m[l],'p')                   # last at place 0, first at place >= mu
    def low(m):                                                  # first step extreme (depth 0): last at depth >= mu: least depth
        mu=S*(m[0]+m[1])
        for l in (0,1): yield (m[l]-mu,l,mu)
    def lasty(l,depth,under,r):                                   # Y begins on the other side of l, place = depth + nodes above
        y=(2-b-r, T-O(r))[1-l]; return y-depth-under[l]
    m=P(0,h)                                                     # L1
    for f in (0,1):
        s=1-f
        for sl,l,d,q in ends(m,X[s],f):
            v=min(sl,lasty(l,d,X,h)); best=max(best,(v,'L1'+q+'RO'[f]+'RO'[l]))
    m=P(0,1)
    for sl,l,d in low(m): best=max(best,(min(sl,lasty(l,d,X,1)),'L0'+'RO'[l]))
    for k in range(1,N):
        r=k/N*(2-b); m2=P(0,r)
        if r+h<=2-b:                                             # L2: M3 < X < M2 ; M2 first on place 0, last on place e >= mu(M2); M3 first at depth e + X
            m3=P(r,r+h); mu2=S*(m2[0]+m2[1]); mu3=S*(m3[0]+m3[1]); un=(X[0]+m2[0],X[1]+m2[1])
            for l2 in (0,1):
                f=1-l2; lo,hi=mu2+X[l2],m2[l2]+X[l2]
                for l in (0,1):
                    Y0=lasty(l,0,un,r+h)
                    v=min(Y0,hi-max(lo,mu3),m3[f]-max(lo,mu3)); best=max(best,(v,'L2d'+'RO'[l2]+'RO'[l]))
                    v=min(lasty(l,m3[l],un,r+h),min(hi,m3[f]-mu3)-lo); best=max(best,(v,'L2p'+'RO'[l2]+'RO'[l]))
        if r<h:                                                  # L4: M3 < M2 < X
            m3=P(r,h); un=(X[0]+m2[0],X[1]+m2[1])
            for f in (0,1):
                for sl,l2,d2,q in ends(m2,X[1-f],f):
                    if sl<=best[0]: continue
                    if q=='d':                                   # place of M2's last = m2[l2]
                        for s3,l,d3,q3 in ends(m3,m2[l2],1-l2): best=max(best,(min(sl,s3,lasty(l,d3,un,h)),'L4d'+q3+'RO'[f]+'RO'[l2]+'RO'[l]))
                    else:
                        for s3,l,d3 in low(m3): best=max(best,(min(sl,s3,lasty(l,d3,un,h)),'L4p'+'RO'[f]+'RO'[l2]+'RO'[l]))
    return best
def climb(seed,secs,XM):
    g=random.Random(seed); t0=time.time(); out=[]
    while time.time()-t0<secs:
        p=rnd(g)
        if p[0]+p[1]>XM: continue
        v=room(p[0],p[1],mk(p[2],p[3]),40)[0]; s=0
        while s<200 and time.time()-t0<secs:
            q=mut(p,g)
            if q[0]+q[1]>XM: continue
            w=room(q[0],q[1],mk(q[2],q[3]),40)[0]
            if w<v: p,v,s=q,w,0
            else: s+=1
        out.append((room(p[0],p[1],mk(p[2],p[3]),1500),[round(x,3) for x in p[:2]],[round(x,3) for x in p[2]],[round(x,2) for x in p[3]]))
    out.sort(key=lambda z:z[0][0]); return out
if __name__=="__main__":
    from multiprocessing import Pool
    secs=float(sys.argv[1]); XM=float(sys.argv[2]) if len(sys.argv)>2 else .9
    K=int(sys.argv[3]) if len(sys.argv)>3 else 4; sd=int(sys.argv[4]) if len(sys.argv)>4 else 50
    with Pool(K) as P: R=sum(P.starmap(climb,[(s+sd,secs,XM) for s in range(K)]),[])
    R.sort(key=lambda z:z[0][0]); print("climbs",len(R)); [print("  ",z) for z in R[:8]]
