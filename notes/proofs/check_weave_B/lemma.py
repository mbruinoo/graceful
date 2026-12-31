"""Lemma 3 of weave_B.md, as in the proof."""
def give_out(br,leaves,side):
    lv=list(leaves);z=lv.pop();g={v:[lv.pop() for _ in range(br[v]-2)] for v in br};assert not lv
    own=lambda v:[x for x in g[v] if side[x]==side[v]]
    oth=lambda v:[x for x in g[v] if side[x]!=side[v]]
    def swap(v,x,u,y): g[v].remove(x);g[u].remove(y);g[v].append(y);g[u].append(x)
    while True:
        odd=[v for v in br if len(own(v))%2]
        t=next(((v,u) for v in odd for u in odd if side[v]!=side[u]),None)
        if t: v,u=t;swap(v,own(v)[0],u,own(u)[0]);continue
        t=next(((v,u) for v in odd for u in odd if v!=u and oth(v)),None)
        if t: v,u=t;swap(v,oth(v)[0],u,own(u)[0]);continue
        break
    pairs=[tuple(odd[i:i+2]) for i in range(0,len(odd)-1,2)];c=None
    if len(odd)%2:
        v=odd[-1]
        x=own(v)[0] if side[z]!=side[v] else (oth(v)[0] if oth(v) else None)
        if x is None: g[v].append(z);z=None;c=v
        else: g[v].remove(x);g[v].append(z);z=x
    return z,c,pairs,g
def good(r,br,side,nl):
    z,c,pairs,g=r;own=lambda v:sum(side[x]==side[v] for x in g[v]);pv={v for p in pairs for v in p}
    al=[x for v in g for x in g[v]]+([z] if z is not None else [])
    return len(set(al))==len(al)==nl and (z is None)==(c is not None) and all(
        (len(g[v])==own(v)==br[v]-1 and own(v)%2==0) if v==c else (len(g[v])==own(v)==br[v]-2 and own(v)%2==1) if v in pv else (len(g[v])==br[v]-2 and own(v)%2==0) for v in br) and all(side[a]==side[b] for a,b in pairs)
