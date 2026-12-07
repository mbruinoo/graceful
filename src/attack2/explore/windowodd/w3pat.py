import sys
from wings import match
from w3cp import gadget
def test(m,v):
    t=2*m+v; R=3*t+6; mu=lambda r:R+1-r
    ar,br=1,m+1; g=gadget(m,t,ar,br)
    if g is None: return 'gad'
    H=set(g); w=v+2; s=v+3; c0=m+2+v; n=t-2*w
    if n<1 or (R-n)%2: return 'n'
    lo=(R-n)//2+1; hi=lo+n-1
    if any(lo<=x<=hi for x in H): return 'hole in core'
    hh=(n+s-1)//2
    if s>hh+1: return 'cp range'
    Dz=[r for r in range(1,lo) if r not in H]
    A=lo-1-c0-n-1; dlo,dhi=A+n+1-hh,A+n+1+hh
    comb={A+n+2-s+2*j for j in range(s)}
    core=set(range(dlo,dhi+1))-comb
    if not core<=set(Dz): return 'core out'
    rest=[r for r in Dz if r not in core]
    G=[m+3+2*i for i in range(w)]
    if not set(G)<=set(rest): return ('G',sorted(rest))
    Dw=[r for r in rest if r not in G]
    X=list(range(m+1,m+t+1)); WX=[x for x in X if not (c0<x<=c0+n)]
    sol=match(G+[mu(x) for x in G],WX,Dw)
    return sol if sol else ('nomatch',G,Dw,WX)
if __name__ == "__main__":
    for m in range(int(sys.argv[1]), int(sys.argv[2])+1):
        row = ''
        for v in range(0, m):
            r = test(m, v)
            row += '#' if isinstance(r, dict) else '.'
        print(m, row, flush=True)
