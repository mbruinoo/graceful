# families.py -- the README section 20 builds of S(J,2,M), as (centre label, [(mid, hub, [leaves])...]),
# labels 0..m.  Sources: ../centre0/coord_check.py (Theorem 20.1, 20.3), ../allJ/coord_allj.py (Theorems 20.6-20.8),
# ../k3/REPORT.md (Rules U and E), README Lemma 20.4 (one more stem).
import sys, os, re
H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(H,'..','centre0')); sys.path.insert(0,os.path.join(H,'..','allJ'))
import coord_check as cc, coord_allj as ca
def osk_seqs(J):
    """all oriented Skolem sequences of order J stored in ../centre0/os*.txt (J=4,5 from README)."""
    if J==4: return [cc.S4]
    if J==5: return [[(9,10,'L'),(5,7,'U'),(1,4,'U'),(2,6,'L'),(3,8,'L')]]
    p=os.path.join(H,'..','centre0','os%d.txt'%J)
    if not os.path.exists(p): return []
    out=[]
    for l in open(p):
        if not l[0].isdigit() or l.startswith('J='): continue
        seq=[]
        for k,a,b,mk in re.findall(r'(\d+):\((\d+),(\d+)\)([LU])',l): seq.append((int(a),int(b),mk))
        out.append(seq)
    return out
def skolem(J,M,seq): return (0,cc.skolem(J,M,seq))
def hubset(J,M): return (0,ca.stems(J,M))           # Thm 20.6 (J=0,1 mod 4) / 20.7 (J=2,3 mod 4, J>=7, J!=6)
def hooked(J,M): return (0,{3:cc.h3,6:cc.h6,7:cc.h7}[J](M))   # Thm 20.3
def ruleU(M):
    m=3*M+6
    return (0,[(m,2,list(range(6,2*M+3,2))+[m-4]),(m-1,3,[1]+list(range(2*M+4,3*M+2))+[m-2]),(m-3,4,list(range(5,2*M+4,2)))])
def ruleE(M):
    assert M%2==0; m=3*M+6; x=M//2+2
    return (1,[(m-M+1,0,list(range(m-M+2,m+1))+[x]),(m-M,M+4,[l for l in range(3,M+4) if l!=x]),(m-M-1,2,list(range(M+5,m-M-1)))])
def plus1(pl,M):
    """Lemma 20.4: S(J,2,M) with centre 0 -> S(J+1,2,M) with a hub at 0."""
    c,st=pl; assert c==0; J=len(st); mp=J*(M+2); m=mp+M+2
    st2=[(a+1,b+1,[l+1 for l in lv]) for a,b,lv in st]
    st2.append((mp+2,0,list(range(mp+3,m+1))))
    return (1,st2)
def tree_and_labels(pl):
    """vertex order as f33sat.py 'stems K 2 M': 0 centre, then per stem mid, hub, leaves.  Returns n,E,lab (0-based labels)."""
    c,st=pl; E=[]; lab=[c]; v=1
    for mid,hub,lv in st:
        E.append((0,v)); E.append((v,v+1)); lab+=[mid,hub]
        for i,l in enumerate(lv): E.append((v+1,v+2+i)); lab.append(l)
        v+=2+len(lv)
    return len(lab),E,lab
