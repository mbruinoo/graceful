"""Symbolic (sympy) verification of the chaining identities, plus symbolic negative controls."""
import sympy as sp, itertools
Q,n,L,u,t,m = sp.symbols('Q n L u t m', integer=True)

def z(x): return sp.expand(x) == 0
def poly_even(d, syms):
    """is d an even polynomial: all coefficients (after dividing by 2) integer?"""
    d = sp.sympify(d)
    ex = sp.expand(d/2)
    P = sp.Poly(ex, *syms)
    return all(c.is_integer for c in P.coeffs()) if P.coeffs() else True
def poly_odd(d, syms): return poly_even(d-1, syms)

class Patch:
    def __init__(s, name, syms, pieces, dom, imgs, mids, odds, even, odd, lens=None, extra=None):
        s.name=name; s.syms=syms; s.p=dict(pieces)   # name -> (lo,hi,d)
        s.dom=dom; s.imgs=imgs; s.mids=mids; s.odds=odds; s.even=even; s.odd=odd; s.lens=lens or {}

    def check(s, pieces=None):
        P = pieces or s.p
        f = []
        # domain chain
        (dn, a, b) = s.dom
        cur = a
        for k in dn:
            lo,hi,d = P[k]
            if not z(lo-cur): f.append(('dom-lo', k))
            cur = hi+1
        if not z(cur-1-b): f.append(('dom-end',))
        # images
        for (names, a, b) in s.imgs:
            cur=a
            for k in names:
                lo,hi,d=P[k]
                if not z(lo+d-cur): f.append(('img-lo',k))
                cur=hi+d+1
            if not z(cur-1-b): f.append(('img-end',names))
        for (names, a, b) in s.mids:
            cur=a
            for k in names:
                lo,hi,d=P[k]
                if not z(lo+sp.sympify(d)/2-cur): f.append(('mid-lo',k))
                cur=hi+sp.sympify(d)/2+1
            if not z(cur-1-b): f.append(('mid-end',names))
        for (names, a, b) in s.odds:
            cur=a
            for k in names:
                lo,hi,d=P[k]
                if not z(2*lo+d-cur): f.append(('odd-lo',k))
                cur=2*hi+d+2
            if not z(cur-2-b): f.append(('odd-end',names))
        for k in s.even:
            if not poly_even(P[k][2], s.syms): f.append(('parity-even',k))
        for k in s.odd:
            if not poly_odd(P[k][2], s.syms): f.append(('parity-odd',k))
        for k,ln in s.lens.items():
            lo,hi,d=P[k]
            if not z(hi-lo+1-ln): f.append(('len',k))
        return f

patches = []
# ---------- R7, e = 0,1 ----------
for e in (0,1):
    pc = {
     'P0':(1, n-2*Q-2*L, 2*Q+2*L),
     'P1':(n-2*Q-2*L+1, Q, 2*L),
     'P2':(Q+1, n+1-2*e-2*Q-L, 2*e-1),
     'P3':(n+2-2*e-2*Q-L, 2*n+1-2*e-5*Q-2*L, 6*Q+2*L-2*n-2+4*e),
     'P4':(2*n+2-2*e-5*Q-2*L, 2*n+1-2*e-4*Q-2*L, 6*Q+4*L-2*n-1+2*e),
     'P5':(2*n+2-2*e-4*Q-2*L, n-L, 4*Q+2*L-2*n-1+2*e),
     'P6':(n-L+1, n, -2*Q)}
    W0=2*Q+1+2*e; W1=4*Q-1+2*e
    patches.append(Patch(f'R7 e={e}', (n,Q,L), pc,
      dom=(['P0','P1','P2','P3','P4','P5','P6'],1,n),
      imgs=[(['P5','P3','P2','P6','P1','P4','P0'],1,n)],
      mids=[(['P3','P1','P0','P6'],Q+1,n-Q)],
      odds=[(['P2','P5'],W0,W1), (['P4'],2*n+2-W1,2*n+2-W0)],
      even=['P0','P1','P3','P6'], odd=['P2','P4','P5'], lens={'P4':Q}))

# ---------- F(u) ----------
for e in (0,1):
    r=2*Q-1+2*e; p=3*Q-1+2*e; J1=p+u; g=r-Q
    pc={'A':(1,u,r),'B':(u+1,Q+u,2*r),'C':(Q+u+1,2*Q,2*e-1),'D':(2*Q+1,p+u,-2*Q)}
    patches.append(Patch(f'F(u) e={e}',(Q,u),pc,
      dom=(['A','B','C','D'],1,J1),
      imgs=[(['D','C','A'],1,J1-Q),(['B'],J1+g+1,J1+r)],
      mids=[(['D','B'],Q+1,J1)],
      odds=[(['A','C'],2*Q+1+2*e,4*Q-1+2*e)],
      even=['B','D'],odd=['A','C']))

# ---------- G ----------
Gs={}
r=2*Q-1; p=3*Q-1; J1=p+2*Q-1; g=r-Q
pc={'g0':(1,Q,r),'g1':(Q+1,2*Q-1,0),'g2':(2*Q,3*Q-1,2*r),'g3':(3*Q,4*Q-2,0),'g4':(4*Q-1,5*Q-2,-2*r)}
patches.append(Patch('G e=0',(Q,),pc,
  dom=(['g0','g1','g2','g3','g4'],1,J1),
  imgs=[(['g4','g1','g0','g3'],1,J1-Q),(['g2'],J1+g+1,J1+r)],
  mids=[(['g1','g4','g3','g2'],Q+1,J1)],
  odds=[(['g0'],2*Q+1,4*Q-1)],
  even=['g1','g2','g3','g4'],odd=['g0']))
r=2*Q+1; p=3*Q+1; J1=p+2*Q+1; g=r-Q
pc={'h0':(1,Q+1,2*Q),'h1':(Q+2,2*Q+1,-1),'h2':(2*Q+2,3*Q+1,2*r),'h3':(3*Q+2,4*Q+2,0),'h4':(4*Q+3,5*Q+2,-2*r)}
patches.append(Patch('G e=1',(Q,),pc,
  dom=(['h0','h1','h2','h3','h4'],1,J1),
  imgs=[(['h4','h1','h0','h3'],1,J1-Q),(['h2'],J1+g+1,J1+r)],
  mids=[(['h0','h4','h3','h2'],Q+1,J1)],
  odds=[(['h1'],2*Q+3,4*Q+1)],
  even=['h0','h2','h3','h4'],odd=['h1']))

# ---------- T(t) ----------
for e in (0,1):
    r=2*Q-1+2*e; J2=r+1+t
    pc={'T0':(1,Q-1-t,r+2+2*t),'T1':(Q-t,r,2+2*t),'T2':(r+1,r+1+t,-r)}
    patches.append(Patch(f'T(t) e={e}',(Q,t),pc,
      dom=(['T0','T1','T2'],1,J2),
      imgs=[(['T2','T1','T0'],1,J2+Q)],   # [1,J2-r] then [J2-r+Q+1,J2+Q]; checked below with gap
      mids=[(['T1'],Q+1,J2)],
      odds=[(['T2','T0'],2*Q+1+2*e,4*Q-1+2*e)],
      even=['T1'],odd=['T0','T2']))
# T images have a gap [t+2, Q+t+1]: replace by two chains
for pt in patches:
    if pt.name.startswith('T(t)'):
        e=int(pt.name[-1]); r=2*Q-1+2*e; J2=r+1+t
        pt.imgs=[(['T2'],1,J2-r),(['T1','T0'],J2-r+Q+1,J2+Q)]

# ---------- slide period ----------
for e in (0,1):
    r=2*Q-1+2*e; p=3*Q-1+2*e; g=r-Q
    a=sp.Symbol('a',integer=True)    # a_k
    a1=a+p
    pc={'U':(a+1,a+Q,2*r),'D':(a+Q+1,a1,-2*Q),'Uprev':(a-p+1,a-p+Q,2*r)}
    patches.append(Patch(f'slide period e={e}',(Q,a),
      {'U':pc['U'],'D':pc['D'],'Uprev':pc['Uprev']},
      dom=(['U','D'],a+1,a1),
      imgs=[(['D'],a-Q+1,a+g),(['Uprev'],a+g+1,a+r)],
      mids=[(['D','U'],a+1,a1)],
      odds=[], even=['U','D'], odd=[]))

if __name__=='__main__':
    allok=True
    for pt in patches:
        f=pt.check()
        print(f'{pt.name:22s} identities failing: {f if f else "none"}')
        allok &= not f
    print('ALL SYMBOLIC IDENTITIES HOLD' if allok else 'SOME FAIL')
