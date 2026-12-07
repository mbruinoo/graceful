import sys; sys.dont_write_bytecode=True
from ref import L6,L8,check
import sympy as sp
# run -> source, from the written argument (AL); verify with actual legs for m<=80
def legs_split(fam,m,nA,nB):
    L=fam(m); return L
def test6(m):
    L=L6(m); A=L[:m]; B=L[m:2*m+1]; S=L[2*m+1:]
    assert len(S)==5
    S1,S2,S3,S4,S5=S
    lab={}
    r=lambda a,b:set(range(a,b+1))
    ok=True
    def eq(x,y,name):
        nonlocal ok
        if set(x)!=set(y) or len(list(x))!=len(set(x)): ok=False;print("MISMATCH",name,m)
    eq([a[1] for a in A], r(m+3,2*m+2),"A.x2")
    eq([b[1] for b in B], r(2*m+5,3*m+5),"B.x2")
    eq([a[2] for a in A], r(3*m+8,4*m+7),"A.x3")
    eq([b[2] for b in B], r(4*m+12,5*m+12),"B.x3")
    eq([b[0] for b in B]+[a[0] for a in A], r(5*m+15,7*m+15),"x1 AB")
    d=lambda t:(abs(t[0]-t[1]),abs(t[1]-t[2]))
    eq([d(a)[1] for a in A]+[d(b)[1] for b in B], r(m+6,3*m+5)|{3*m+7},"L3 AB")
    eq([d(b)[0] for b in B], r(3*m+10,4*m+10),"B.L2")
    eq([d(a)[0] for a in A], r(4*m+13,5*m+12),"A.L2")
    eq([d(s)[1] for s in S],{m+3,m+4,3*m+8,m+1,m+2},"S L3")
    eq([d(s)[0] for s in S],{m+5,3*m+6,4*m+12,3*m+9,5*m+14},"S L2")
    eq([s[0] for s in S],{4*m+11,7*m+16,5*m+13,7*m+17,7*m+18},"S L1")
    return ok
def test8(m):
    L=L8(m); A=L[:m]; B=L[m:2*m+2]; S=L[2*m+2:]
    assert len(S)==6
    r=lambda a,b:set(range(a,b+1)); ok=True
    def eq(x,y,name):
        nonlocal ok
        if set(x)!=set(y) or len(list(x))!=len(set(x)): ok=False;print("MISMATCH",name,m)
    d=lambda t:(abs(t[0]-t[1]),abs(t[1]-t[2]))
    eq([b[1] for b in B], r(m+3,2*m+4),"B.x2")
    eq([a[1] for a in A], r(2*m+7,3*m+6),"A.x2")
    eq([b[2] for b in B], r(3*m+8,4*m+9),"B.x3")
    eq([a[2] for a in A], r(4*m+15,5*m+14),"A.x3")
    eq([b[0] for b in B]+[a[0] for a in A]+[S[0][2]], r(5*m+18,7*m+20),"x1 AB + S1.x3")
    eq([b[0] for b in B], {5*m+16+2*i for i in range(1,m+3)},"B.x1 parity")
    eq([d(b)[1] for b in B], {m+4+2*j for j in range(m+2)},"B.L3")
    eq([d(a)[1] for a in A], {m+9+2*j for j in range(m)},"A.L3")
    eq([d(a)[0] for a in A], r(3*m+14,4*m+13),"A.L2")
    eq([d(b)[0] for b in B], r(4*m+15,5*m+16),"B.L2")
    eq([d(s)[0] for s in S],{3*m+10,3*m+12,3*m+11,3*m+8,3*m+13,5*m+19},"S L2")
    eq([d(s)[1] for s in S],{m+7,m+5,m+1,m+2,3*m+9,m+3},"S L3")
    eq([s[0] for s in S],{7*m+22,7*m+23,5*m+17,7*m+21,4*m+14,7*m+24},"S L1")
    return ok
bad=0
for m in range(0,151):
    bad+= (not test6(m)) + (not test8(m))
print("source-assignment mismatches:",bad)
