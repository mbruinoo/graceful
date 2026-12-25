"""AS PRINTED: this file copies the L0 condition of section 3 (a + threshold <= 1), which is WRONG (see inner3_A.md, finding 3); modes.py is the corrected check.
Section 3 of INNER3.md with a margin k in every inequality (own derivation; t = 1, R - t = 1). a, b = O- and R-nodes before v, h = 1 - b.
For each (a, b): L1, L0, L2 (both sizes) tried; if all can fail for some path, the least slack of L4 over all paths that make them fail (path = O-nodes against R-nodes, slope 1/2 to 2).
python3 short_x.py k... : least slack and where. A second line: random paths, L4 not needed if another layout works."""
import sys, random
S=.26
def cell(a,b,k):
    h=1-b
    if a>=3*S*h+k or a+3*S+k<=1: return None                    # L1, L0 for every path
    r0lo=None
    m2=3*(3*S*h-a+k)                                             # L2, the short M2: works for every path
    if m2<=1-a-k and S*m2+a+k<=h: return None
    if S*(1-a)+a+2*k>h: return ('L2 size',-1)
    o0=3*S*h-a+k; r0=1-a-k-o0                                    # |M2| = 1 - a - k failed: the path has at most o0 at r0
    if o0<r0/2: return None
    r1=max(a+k,(3*S*h+k)/(1+3*S))
    o1=min(2*r1, o0+2*(r1-r0) if r1>=r0 else o0-(r0-r1)/2)       # most O-nodes when r1 is reached
    H=max((a-k)/S-h, (1-a-k)/S-1-2*b)                            # L1 and L0 fail: at least that many O-nodes when h, 1 is reached
    if H>o0+2*(h-r0): return None
    return ('L4',min(a-k-S*(r1+o1), H-o1-r1-k, 1-a-o1-k, h-r1-k))
def grid(k,N=900):
    w=(9,None)
    for i in range(N+1):
        b=.67*i/N
        for j in range(N+1):
            a=.9*j/N
            if a>2*b+k or a<b/2-k or a+b>1+k: continue
            c=cell(a,b,k)
            if c and c[1]<w[0]: w=(c[1],(round(a,3),round(b,3),c[0]))
    return w
for k in map(float,sys.argv[1:] or (0,.004,.006,.007,.008)): print(k,grid(k),flush=True)
def room(a,b,O,N):                                              # best layout for one path, exact conditions of the limit, no case analysis
    h=1-b; H=O(h); best=max(a-S*(h+H), 1-a-S*(1+O(1))); how='L1/L0'
    for m in range(1,N):
        r=m/N; o=O(r)
        if r+o<=1-a:                                             # L2: M2 = first r R-nodes, then M3 with h of them; d = place reached, from a + mu(M2) to a + o
            M3=S*(h+O(r+h)-o); v=min(1-a-r-o, a+o-M3, h-M3, h-a-S*(r+o))
            if v>best: best,how=v,'L2'
        if r<h:
            v=min(a-S*(r+o), r-a, r-S*(h-r+H-o), H-o-r, 1-a-o)
            if v>best: best,how=v,'L4'
    return best,how
random.seed(1); w=[]
for _ in range(60000):
    b=random.random()*.67; a=min(1-b,b*random.uniform(.5,2)); n=random.randint(1,5); cut=sorted(random.random() for _ in range(n-1))+[9]; sl=[random.choice((.5,1,2,random.uniform(.5,2))) for _ in range(n)]
    def O(r,cut=cut,sl=sl):
        o=p=0
        for c,s in zip(cut,sl):
            q=min(r,c); o+=max(0,q-p)*s; p=max(p,q)
        return o
    if a+b>.98: continue
    v=room(a,b,O,40)[0]
    if v<.03: w.append((room(a,b,O,1500),round(a,3),round(b,3),[round(x,2) for x in cut],[round(x,2) for x in sl]))
w.sort(key=lambda z:z[0][0])
print("random paths, |X| <= 0.98, L0 L1 L2 L4 only: least room")
for z in w[:6]: print(z)
