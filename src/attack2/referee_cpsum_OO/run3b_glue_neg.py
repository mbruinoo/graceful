import sympy as sp
from run3_sym import *
# ---- gluing identities (symbolic J1,J2,m,Q; e numeric)
J1,J2,mm = sp.symbols('J1 J2 m', integer=True)
fails=[]
for e in (0,1):
    r=2*Q-1+2*e; p=3*Q-1+2*e; g=r-Q
    N=J1+J2+mm*p
    aM=J1+mm*p                      # a_m = n-J2
    if not z(aM-(N-J2)): fails.append('am')
    ak=sp.Symbol('a',integer=True)
    # chain: D_k end +1 -> U_{k-1}?  order in image line: D_k [a-Q+1,a+g], U_{k-1}[a+g+1,a+r], next D_{k+1} starts a+p-Q+1
    if not z((ak+r+1)-(ak+p-Q+1)): fails.append(('Dnext',e))
    # low patch top block ends at J1+r, D_1 starts a_1-Q+1
    if not z((J1+r+1)-(J1+p-Q+1)): fails.append(('low-D1',e))
    # reflected top patch images: pi maps to [1,J2-r] u [J2-r+Q+1, J2+Q]; reflect x->N+1-x
    lo1,hi1 = N+1-(J2+Q), N+1-(J2-r+Q+1)
    lo2,hi2 = N+1-(J2-r), N
    if not z(lo1-(aM-Q+1)): fails.append(('top1lo',e))
    if not z(hi1-(aM+g)):   fails.append(('top1hi',e))
    if not z(lo2-(aM+r+1)): fails.append(('top2lo',e))
    if not z((aM+g+1)-(aM+g+1)) : pass
    # U_{m-1} image [a_m+g+1, a_m+r] sits between: top1hi+1 = a_m+g+1 ; U end +1 = lo2
    if not z(aM+r+1-lo2): fails.append(('Uend',e))
    # low patch: [1,J1-Q] then D_0 [J1-Q+1,J1+g]
    if not z((J1-Q+1)-((J1)-Q+1)): fails.append('x')
    # mids: low [Q+1,J1]; slide [J1+1,a_m]; top reflected: 2n+2-2*(x+pi)/2 -> [N+1-J2, N-Q]
    if not z((N+1-J2)-(aM+1)): fails.append(('mid-top-lo',e))
    if not z(N-(N-Q)-Q): fails.append('mid-top-hi')
    # odd: W-bar = 2N+2-W : reflected top gives 2N+2-(W0..W1)
print('gluing identity failures:', fails)

# residue claim: J1-p in [0,Q] u {2Q-1+2e}, J2-r in [0,Q] => J1+J2-p-r covers [0,p]
for e in (0,1):
  for Qn in range(1,60):
    p=3*Qn-1+2*e; r=2*Qn-1+2*e
    vals=set()
    for uu in list(range(0,Qn+1))+[2*Qn-1+2*e]:
        for tt in range(-1,Qn):
            vals.add(uu+(tt+1))
    assert vals==set(range(0,p+1)),(Qn,e)
print('residue coverage J1+J2-p-r covers [0,p]: verified Q<60, e=0,1')

# ---- symbolic negative controls: perturb every piece parameter of every patch
tot=0; missed=[]
for pt in patches:
    for k,(lo,hi,d) in pt.p.items():
        for which in range(3):
            for dl in (-2,-1,1,2):
                P=dict(pt.p)
                v=[lo,hi,d]; v[which]=v[which]+dl
                P[k]=tuple(v)
                tot+=1
                if not pt.check(P): missed.append((pt.name,k,'lo hi d'.split()[which],dl))
print('symbolic negative controls:',tot,'perturbations; accepted (should be 0):',len(missed),missed[:10])
