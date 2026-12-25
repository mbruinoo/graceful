# SUPERSEDED by ../inner4/sizes.py. The L0 line below is false: it leaves out the nodes of X on side R (referee A, inner3_A.md, finding 3). Kept as the record of what INNER3.md printed.
# Case III of INNER3.md: after L1, L0, L2 fail (each with margin k), does L4 always hold with margin k? Exact inequalities of the hand proof on a fine grid of (a,b).
def ok(k,N=700,mu=.26):
    worst=9;arg=None
    for i in range(1,N):
        b=.67*i/N
        for j in range(1,N):
            a=.67*j/N
            if a>2*b+k or a<b/2-k or a+b>1+k: continue
            h=1-b
            if a-k>=mu*3*h: continue                       # L1
            if a+mu*3+k<=1: continue                       # L0
            m2=3*(mu*3*h-a+k)                              # L2 with this size of M2
            if m2<=1-a-k and mu*m2+a+k<=h: continue
            if mu*(1-a-k)+a+k>h: return -1,(a,b,'L2 size')
            r0=1-a-k-(3*mu*h-a+k); o0=3*mu*h-a+k            # path passes r0 at most at height o0
            if o0<r0/2: continue                           # impossible path
            H=max((a-k)/mu-h,(1-a-k)/mu-1-2*b)
            if H>o0+2*(h-r0): continue                     # impossible path
            r1=max(a+k,(3*mu*h+k)/(1+3*mu)); o1=min(2*r1,o0+2*max(0,r1-r0))
            s=min(a-k-mu*(r1+o1),H-o1-r1-k,1-a-o1-k,h-r1-k)
            if s<worst: worst,arg=s,(round(a,3),round(b,3))
    return worst,arg
import sys
for k in map(float,sys.argv[1:] or [0,.002,.004,.006,.008]): print(k,ok(k))
