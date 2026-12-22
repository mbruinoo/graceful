"""Slots allowed by the balance rule (README §41), by dynamic programming over places.
Weight of a node = (its number of edges) - 1, the edge above the root not counted.  For each side, with places
0..m-1, the doubled distance from the middle is 2p - (m-1).  t is allowed when the weighted sums of the two
sides can cancel with the root on place t of its side."""
import sys
sys.path.insert(0,'.')
from brk import parse
def side_sums(weights,m,fixed=None):
    """weights: list of weights of the free nodes on this side (len = m or m-1); fixed=(w,t) for the root.
    returns the set of achievable sums as a python int bitset with offset OFF."""
    from collections import Counter
    c=Counter(weights); a=c.get(1,0); b=c.get(2,0); z=c.get(0,0)
    others={k:v for k,v in c.items() if k not in (0,1,2)}
    assert not others, 'weights above 2 not supported'
    OFF=4*m*m+10
    st={(0,0):1<<OFF}
    used=0
    for p in range(m):
        x=2*p-(m-1)
        fx=dict([(fixed[1],fixed[0])]) if isinstance(fixed,tuple) else (fixed or {})
        if p in fx:
            w=fx[p]
            st={k:(v<<(w*x) if w*x>=0 else v>>(-w*x)) for k,v in st.items()}
            continue
        nst={}
        for (i1,i2),v in st.items():
            zu=used-i1-i2
            if zu<z: nst[(i1,i2)]=nst.get((i1,i2),0)|v
            if i1<a:
                y=v<<x if x>=0 else v>>(-x); nst[(i1+1,i2)]=nst.get((i1+1,i2),0)|y
            if i2<b:
                y=v<<(2*x) if x>=0 else v>>(-2*x); nst[(i1,i2+1)]=nst.get((i1,i2+1),0)|y
        st=nst; used+=1
    return st.get((a,b),0),OFF
def allowed(nm):
    par,dep=parse(nm); n=len(par)
    ch=[0]*n
    for v in range(1,n): ch[par[v]]+=1
    w=[ch[v]-1 if v==0 else ch[v] for v in range(n)]
    if n==1: return [0]
    side=[d%2 for d in dep]; f=side.count(0); g=n-f
    w1=[w[v] for v in range(n) if side[v]==1]
    w0=[w[v] for v in range(1,n) if side[v]==0]
    B,OB=side_sums(w1,g)
    # reverse B: sums s achievable on side 1 -> need -s on side 0
    res=[]
    for t in range(f):
        A,OA=side_sums(w0,f,(w[0],t))
        # need a in A, b in B with a+b=0: a-OA + b-OB = 0
        # iterate the smaller set bits
        ok=False; bb=B; 
        while bb:
            low=bb&-bb; s=low.bit_length()-1-OB
            if (A>>(OA-s))&1: ok=True;break
            bb^=low
        if ok: res.append(t)
    return res
def feasible(nm,fixed):
    """fixed: {node: place}.  True when the balance rule can hold with those nodes on those places."""
    par,dep=parse(nm); n=len(par)
    ch=[0]*n
    for v in range(1,n): ch[par[v]]+=1
    w=[ch[v]-1 if v==0 else ch[v] for v in range(n)]
    side=[d%2 for d in dep]; m=[side.count(0),n-side.count(0)]
    R=[]
    for c in (0,1):
        fx={p:w[v] for v,p in fixed.items() if side[v]==c}
        if len(fx)<sum(1 for v in fixed if side[v]==c): return False
        free=[w[v] for v in range(n) if side[v]==c and v not in fixed]
        R.append(side_sums(free,m[c],fx))
    (A,OA),(B,OB)=R; bb=B
    while bb:
        low=bb&-bb; s_=low.bit_length()-1-OB
        if OA-s_>=0 and (A>>(OA-s_))&1: return True
        bb^=low
    return False
if __name__=='__main__':
    for nm in sys.argv[1:]: print(nm,allowed(nm))
