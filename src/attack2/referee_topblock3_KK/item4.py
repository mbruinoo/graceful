import sympy as sp
from fam import *
p=sp.symbols('p',integer=True,positive=True)
def merge(segs,step):
    # segs: list of (start,end) progressions with given step; merge symbolic-adjacent ones; order by numeric probe
    probe={p:1000}
    segs=[(sp.sympify(a),sp.sympify(b)) for a,b in segs]
    segs=sorted(segs,key=lambda s:(s[0].subs(probe)))
    out=[list(segs[0])]
    for a,b in segs[1:]:
        if sp.simplify(a-out[-1][1]-step)==0: out[-1][1]=b
        else: out.append([a,b])
    return [tuple(sp.expand(x) for x in o) for o in out]
def check(name,n,rows,target_odd,target_even):
    # rows (lo,hi,c): sigma=i+c
    dom=merge([(lo,hi) for lo,hi,c in rows],1)
    img=merge([(lo+c,hi+c) for lo,hi,c in rows],1)
    ok_dom = dom==[(sp.Integer(1),sp.expand(n))]
    ok_img = img==[(sp.Integer(1),sp.expand(n))]
    odd=[];even=[]
    probe={p:1000}
    for lo,hi,c in rows:
        s0=2*lo+c; s1=2*hi+c
        s0=sp.expand(s0); assert sp.Poly(s0,p).coeff_monomial(p)%2==0
        par=s0.subs(p,0)%2
        (odd if par==1 else even).append((s0,s1))
    mo=merge(odd,2); me=merge(even,2)
    exp_o=merge(target_odd,2); exp_e=merge(target_even,2)
    ok_s = (mo==exp_o) and (me==exp_e)
    # count of sums equals n (distinctness): total sizes
    tot=sum((hi-lo+1) for lo,hi,c in rows)
    print(name,"domain tiles [1,n]:",ok_dom,"| images tile [1,n]:",ok_img,"| sums = target (odd,even merged):",ok_s,"| rows total==n:",sp.simplify(tot-n)==0)
    if not ok_s: print("  got odd",mo,"even",me,"exp",exp_o,exp_e)
P=p
check("s=1 h=2p",4*P,[(1,P,2*P),(P+1,P+1,-1),(P+2,2*P+1,2*P-1),(2*P+2,3*P,-2*P-1),(3*P+1,4*P,-2*P)],
  [(2*P+1,4*P-1),(4*P+3,6*P+1)],[(2*P+2,6*P)])
check("s=1 h=2p+1",4*P+2,[(1,P,2*P+1),(P+1,P+1,0),(P+2,2*P+2,2*P),(2*P+3,3*P+2,-2*P-2),(3*P+3,4*P+2,-2*P-1)],
  [(2*P+3,4*P+1),(4*P+5,6*P+3)],[(2*P+2,6*P+4)])
check("s=2 h=2p",4*P-1,[(1,P-2,2*P+1),(P-1,P-1,3),(P,P+1,0),(P+2,2*P+1,2*P-2),(2*P+2,2*P+2,-1),(2*P+3,3*P+1,-2*P-2),(3*P+2,4*P-1,-2*P+1)],
  [(2*P+1,4*P-3),(4*P+3,6*P-1)],[(2*P,6*P)])
check("s=2 h=2p+1",4*P+1,[(1,P,2*P+4),(P+1,P+3,-1),(P+4,P+5,-6),(P+6,2*P+2,2*P-1),(2*P+3,2*P+5,-1),(2*P+6,3*P+2,-2*P-5),(3*P+3,4*P+1,-2*P)],
  [(2*P+1,4*P-1),(4*P+5,6*P+3)],[(2*P+2,6*P+2)])
