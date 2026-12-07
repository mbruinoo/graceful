"""'Tops' rule: k legs of length 2 start at the k top labels m-k+1..m; their second
labels (holes) sit near 2M/3 where M = m-k = L+k; the long leg spirals over [0..m] minus
the 2k short labels. Core data: hole offsets G (holes 2q+g, M=3q+rho) and a bijection t."""
from spiral import spiral
from check import check_deal
def build(L,k,G,T):
    """G: list of hole offsets, T: matching list of top indices (leg 0 -> m-T[i] -> 2q+G[i])."""
    m=L+2*k; M=L+k; q,rho=divmod(M,3)
    short=[[m-t, 2*q+g] for g,t in zip(G,T)]
    H={v for l in short for v in l}
    if len(H)!=2*k: return None
    return [spiral(m,H)[1:]]+short
def odd_rule(L,k):
    """k odd, L+k = 1 mod 3: holes (k+1)/2 - r, top index 2r mod k."""
    G=[(k+1)//2-r for r in range(k)]; T=[(2*r)%k for r in range(k)]
    return build(L,k,G,T)
if __name__=="__main__":
    bad=[]; cnt=0
    for k in range(1,42,2):
        for L in range(1,700):
            if (L+k)%3!=1: continue
            d=odd_rule(L,k)
            ok = d is not None and check_deal(d,[L]+[2]*k)[0]
            cnt+=1
            if not ok: bad.append((k,L))
    print(cnt,"cases; failures (k,L) with L>=3k:",[x for x in bad if x[1]>=3*x[0]][:20])
    import collections
    mx=collections.defaultdict(int)
    for k,L in bad: mx[k]=max(mx[k],L)
    print("largest failing L per k:",dict(mx))
