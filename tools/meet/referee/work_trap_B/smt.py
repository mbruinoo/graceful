# Referee B. Step (d) with r UNKNOWN, as a formula in linear integer arithmetic, decided by z3. Written before reading symb.cpp.
# Every step type in every order; the slots are integer unknowns; unsat = no such chain for ANY r in the range.
import sys,itertools,z3
class Num:  # the same rules on plain ints (for testing) ...
    ite=staticmethod(lambda c,a,b:a if c else b); And=staticmethod(lambda *a:all(a)); Or=staticmethod(lambda *a:any(a)); Not=staticmethod(lambda a:not a)
class Sym:  # ... and on unknowns
    ite=staticmethod(z3.If); And=staticmethod(lambda *a:z3.And(*a) if a else z3.BoolVal(True)); Or=staticmethod(lambda *a:z3.Or(*a) if a else z3.BoolVal(False)); Not=staticmethod(z3.Not)
def mn(O,a,b): return O.ite(a<=b,a,b)
def ab(O,a): return O.ite(a>=0,a,-a)
class Line:
    """zigzag on r nodes with t nodes put in later. new[i]=(slot, parent) parent: 'v', 'T' (zigzag tip) or index of a new node"""
    def __init__(s,r,T): s.r,s.t,s.pos,s.par,s.T,s.legs=r,0,[],[],T,[['T']]
    def m(s): return s.r+s.t
    def slot(s,p): return 0 if p=='v' else s.T if p=='T' else s.pos[p]
def b01(O,c): return O.ite(c,1,0)
def cross(O,a,b,g): return O.Or(O.And(a<g,b>=g),O.And(b<g,a>=g))     # bracket a-b passes over the gap just before slot g
def kz(O,L,g):                                                        # number of zigzag brackets over gap g
    o=g-sum(b01(O,p<g) for p in L.pos); return mn(O,2*o-1,2*(L.r-o))
def tipslot(L,leg): return 'v' if leg>=len(L.legs) else L.legs[leg][-1]
def after(O,L,g,parents):
    """node in at gap g; returns shifted copy (new node not yet hung)"""
    M=Line(L.r,O.ite(L.T>=g,L.T+1,L.T)); M.t=L.t; M.pos=[O.ite(p>=g,p+1,p) for p in L.pos]; M.par=list(L.par); M.legs=[list(l) for l in L.legs]; return M
def hang(M,g,p,leg):
    M.pos.append(g); M.par.append(p); M.t+=1
    if leg>=len(M.legs): M.legs.append([len(M.pos)-1])
    else: M.legs[leg].append(len(M.pos)-1)
def single(O,L,leg,g):
    """T2: gap sorted, new bracket has length m-k. Returns (condition, new line)"""
    m=L.m(); p=tipslot(L,leg); cs=[O.And(1<=g,g<=m)]; B=[(L.slot(q),L.pos[i]) for i,q in enumerate(L.par)]
    c=[cross(O,a,b,g) for a,b in B]; k=kz(O,L,g)+sum(b01(O,x) for x in c)
    for x,(a,b) in zip(c,B): cs.append(x==(ab(O,a-b)>=m-k))
    M=after(O,L,g,None); cs.append(ab(O,M.slot(p)-g)==m-k); hang(M,g,p,leg); return O.And(*cs),M
def pair(O,L,l1,l2,g1,g2):
    """first node to gap g1 (1..m), second to gap g2 (1..m+1) of the line with the first in; both on OLD tips.
    Old lengths 1..m-1 with k=number of new nodes passed over must read 0^(D1-1) {1|20}* 2^(m+1-D2) (T4 in old lengths)."""
    m=L.m(); p1,p2=tipslot(L,l1),tipslot(L,l2); cs=[O.And(1<=g1,g1<=m,1<=g2,g2<=m+1)]
    A=after(O,L,g1,None); C=after(O,A,g2,None); x1=O.ite(g1>=g2,g1+1,g1); x2=g2
    d1=ab(O,C.slot(p1)-x1); d2=ab(O,C.slot(p2)-x2); D1=mn(O,d1,d2); D2=d1+d2-D1; cs.append(D1<D2)
    old2=O.ite(g2<=g1,g2,g2-1)                         # gap of the second node in the old line
    n=[]; V=[]
    for i,q in enumerate(L.par):
        a,b=L.slot(q),L.pos[i]; V.append(ab(O,a-b)); n.append(b01(O,cross(O,a,b,g1))+b01(O,cross(O,a,b,old2)))
    z1,z2=kz(O,L,g1),kz(O,L,old2); lo=mn(O,z1,z2); hi=z1+z2-lo; nz=L.r-1; Z0=nz-hi; Z2=lo   # zigzag: 0,1,2 is nondecreasing in length
    NZ=lambda x: x-sum(b01(O,v<=x) for v in V)         # zigzag brackets of old length <= x  (0<=x<=m-1)
    # zero range 1..D1-1, two range D2-1..m-1, middle D1..D2-2
    cs.append(D2-2<=m-1); e0=Z0-NZ(D1-1); e2=Z2-(nz-NZ(D2-2)); cs+= [e0>=0,e2>=0]
    P0=[];P2=[]
    for i,v in enumerate(V):
        low,high=v<=D1-1,v>=D2-1
        up=[O.And(V[j]==v+1,n[j]==0) for j in range(len(V)) if j!=i]; upany=[V[j]==v+1 for j in range(len(V)) if j!=i]
        dn=[O.And(V[j]==v-1,n[j]==2) for j in range(len(V)) if j!=i]; dnany=[V[j]==v-1 for j in range(len(V)) if j!=i]
        zu=O.And(O.Not(O.Or(*upany)),v+1<=D2-2,NZ(v+1)<=Z0)
        zd=O.And(O.Not(O.Or(*dnany)),v-1>=D1,(nz-NZ(v-2))<=Z2)
        mid2=O.And(O.Not(low),O.Not(high),n[i]==2); mid0=O.And(O.Not(low),O.Not(high),n[i]==0)
        cs+= [O.Or(O.Not(low),n[i]==0),O.Or(O.Not(high),n[i]==2),
              O.Or(O.Not(mid2),O.Or(zu,O.And(O.Or(*up),v+1<=D2-2))),O.Or(O.Not(mid0),O.Or(zd,O.And(O.Or(*dn),v-1>=D1)))]
        P0.append(b01(O,O.And(mid2,zu))); P2.append(b01(O,O.And(mid0,zd)))
    cs+= [e0==sum(P0),e2==sum(P2)]
    hang(A,g1,p1,l1); C=after(O,A,g2,None); hang(C,g2,p2,l2); return O.And(*cs),C
def start(r,T,j):
    """open line with r nodes: zigzag on r-j nodes, j single leaves of v on the last slots. T=floor((r-j)/2)=slot of the zigzag tip"""
    L=Line(r-j,T)
    for i in range(j): hang(L,L.r+i,'v',99)
    return L
def stays_open(O,L0,kind,l1,l2,g1,g2):
    """the steps from an open line to an open line (part (b)): tip into the gap under every bracket, or a new leaf of v
    on the last slots, beyond the zigzag"""
    h=L0.r-L0.T; n=len(L0.legs); q=L0.r
    if kind==1: return g1==h if l1==0 else g1>=q if l1>=n else False
    if l1==0 and l2>=n: return O.And(g1==h,g2>=q+1)
    if l1>=n and l2>=n: return O.And(g1>=q,g2>=q)
    return False
def moves(L,K):
    n=len(L.legs); out=[(1,l,None) for l in range(n+(n<K))]
    out+=[(2,a,b) for a in range(n+(n<K)) for b in range(a+1,n+(n<K))]
    if n+2<=K: out.append((2,n,n+1))
    return out
