# Check Theorem A (families A-E, spider (L,2,1)) and Theorem B (F,G1,G2, spider (L,2,2)) of REPORT.md section 3.
import sys
LMAX=3000
def zigzag_rest(m, used):
    X=[0]+sorted(set(range(1,m+1))-set(used))
    path=[]; i,j=0,len(X)-1; t=0
    while i<=j:
        if t==0: path.append(X[i]); i+=1
        else: path.append(X[j]); j-=1
        t^=1
    return path[1:]                      # labels after the centre
def valid(m, legs):                      # from the definition; legs = label sequences after centre 0
    seen={0}; lens=set()
    for lg in legs:
        prev=0; pd=10**9
        for x in lg:
            if not (0<=x<=m) or x in seen: return False
            seen.add(x); d=abs(x-prev)
            if d in lens or d<1 or not d<pd: return False
            lens.add(d); pd=d; prev=x
    return seen==set(range(m+1)) and lens==set(range(1,m+1))
def mk21(leaf, two, L):
    m=L+3
    used=[leaf]+list(two)
    return m,[zigzag_rest(m,used),list(two),[leaf]]
def mk22(l1,l2,L):
    m=L+4
    used=list(l1)+list(l2)
    return m,[zigzag_rest(m,used),list(l1),list(l2)]
def A(L):  # L%3==1, L>=4
    q=(L+2)//3; m=3*q+1; return mk21(m-1,(m,2*q),L)
def B(L):  # L%3==0, L>=3
    q=(L+3)//3; m=3*q; return mk21(m,(m-1,2*q-1),L)
def C(L):  # L%5==1, L>=6
    p=(L-1)//5; m=5*p+4; return mk21(p+1,(m,2*p+2),L)
def D(L):  # L%5==3, L>=3
    p=(L-3)//5; m=5*p+6; return mk21(3*p+3,(m,4*p+4),L)
def E(L):  # L%5==2, L>=7
    p=(L-2)//5; m=5*p+5; return mk21(m,(3*p+2,4*p+3),L)
def F(L):  # L%3==2, L>=5
    q=(L+4)//3; m=3*q; return mk22((m,2*q-2),(m-1,2*q),L)
def G1(L): # L%5==2, L>=7
    p=(L+3)//5; m=5*p+1; return mk22((m,4*p),(m-1,2*p-1),L)
def G2(L): # L%5==3, L>=8
    p=(L+2)//5; m=5*p+2; return mk22((m,2*p+2),(p+1,2*p+1),L)
fams=[("A",A,lambda L:L%3==1 and L>=4,3),("B",B,lambda L:L%3==0 and L>=3,3),
      ("C",C,lambda L:L%5==1 and L>=6,3),("D",D,lambda L:L%5==3 and L>=3,3),
      ("E",E,lambda L:L%5==2 and L>=7,3),
      ("F",F,lambda L:L%3==2 and L>=5,4),("G1",G1,lambda L:L%5==2 and L>=7,4),
      ("G2",G2,lambda L:L%5==3 and L>=8,4)]
bad={}
cnt={}
for name,f,rng,T in fams:
    cnt[name]=0; bad[name]=[]
    for L in range(3,LMAX+1):
        if not rng(L): continue
        m,legs=f(L)
        assert m==L+T
        cnt[name]+=1
        if not valid(m,legs): bad[name].append(L)
for n in cnt: print(f"family {n}: tested {cnt[n]} values of L (<= {LMAX}), failures {bad[n][:20]} (count {len(bad[n])})")
# coverage of A-E for (L,2,1)
cover=[L for L in range(3,LMAX+1) if any(rng(L) for nm,f,rng,T in fams[:5])]
unc=[L for L in range(3,LMAX+1) if L not in set(cover)]
print("A-E uncovered L in 3..%d: all satisfy L%%15 in {5,14}? %s; count %d"%(LMAX,all(L%15 in (5,14) for L in unc),len(unc)))
print("L with L%15 in {5,14} but covered:",[L for L in cover if L%15 in (5,14)])
print("first uncovered:",unc[:8])
# Theorem B coverage
covB=set(L for L in range(3,LMAX+1) if any(rng(L) for nm,f,rng,T in fams[5:]))
uncB=[L for L in range(3,LMAX+1) if L not in covB]
print("F,G1,G2 uncovered, residues mod 15:",sorted(set(L%15 for L in uncB)),"first:",uncB[:12])
# negative control: the checker must reject perturbed formulas
m,legs=A(31); assert valid(m,legs)
m,legs=mk21(m-1,(m,2*((31+2)//3)+1),31); assert not valid(m,legs)
m,legs=F(32); assert valid(m,legs)
m,legs=mk22((m,2*((32+4)//3)-1),(m-1,2*((32+4)//3)),32); assert not valid(m,legs)
print("negative controls rejected")
