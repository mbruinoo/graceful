import itertools, random
from collections import Counter
from kk_gadget import skew_perm, jumps

def nonnesting(F):
    for (l1,r1) in F:
        for (l2,r2) in F:
            if l1<l2 and r2<r1: return False
    return True
def family_shape(F,alpha):
    """Lemma I proof: sort by (l,r); column c = [#{r<=c}, #{l<=c}) ; returns b,c lists and beta"""
    Fs=sorted(F)
    b=[sum(1 for (l,r) in Fs if r<=c) for c in range(alpha)]
    cc=[sum(1 for (l,r) in Fs if l<=c) for c in range(alpha)]
    return b,cc,len(Fs)
def family_target(F,alpha):
    h=[sum(1 for (l,r) in F if l<=c<r) for c in range(alpha)]
    return Counter(h)+Counter(-(r-l) for (l,r) in F)

# (1) Lemma I forward: all multisets of nonempty intervals in [0,alpha), alpha<=5, |F|<=5
tot=0;bad=0;nn=0
for alpha in range(1,6):
    ivs=[(l,r) for l in range(alpha) for r in range(l+1,alpha+1)]
    for k in range(0,6):
        for F in itertools.combinations_with_replacement(ivs,k):
            tot+=1
            if not nonnesting(F): continue
            nn+=1
            b,c,beta=family_shape(F,alpha)
            assert all(b[i]<=c[i] for i in range(alpha)) and all(b[i]<=b[i+1] and c[i]<=c[i+1] for i in range(alpha-1))
            rho=skew_perm(b,c,beta)
            if jumps(rho)!=family_target(F,alpha): bad+=1
print("Lemma I forward: families",tot,"non-nesting",nn,"failures",bad)

# (2) converse: all skew shapes (b,c,beta) small; rows -> intervals; non-nesting; reconstructed target equal; note empty rows
tot=0;bad=0;emp=0;rowsOK=0
def nd_seqs(a,top):
    return itertools.combinations_with_replacement(range(top+1),a)
for alpha in range(1,6):
    for beta in range(0,6):
        for b in nd_seqs(alpha,beta):
            for c in nd_seqs(alpha,beta):
                if any(b[i]>c[i] for i in range(alpha)): continue
                tot+=1
                F=[]
                for y in range(beta):
                    lo=sum(1 for i in range(alpha) if c[i]<=y); hi=sum(1 for i in range(alpha) if b[i]<=y)
                    F.append((lo,hi))
                if any(l>=r for l,r in F): emp+=1; continue
                if not nonnesting(F): bad+=1; continue
                # shape heights/widths equal family target
                if family_target(F,alpha)!=Counter(c[i]-b[i] for i in range(alpha))+Counter(-(hi-lo) for lo,hi in F): bad+=1
print("Lemma I converse: shapes",tot,"with an empty row (not nonempty interval)",emp,"nesting/mismatch among others",bad)

# (3) glue lemma: random pairs of non-nesting families
random.seed(1)
def randfam():
    while True:
        alpha=random.randint(1,5); k=random.randint(0,5)
        ivs=[(l,r) for l in range(alpha) for r in range(l+1,alpha+1)]
        F=[random.choice(ivs) for _ in range(k)]
        if nonnesting(F): return F,alpha
bad=0;n=0
for _ in range(20000):
    F1,a1=randfam(); F2,a2=randfam()
    G=list(F1)+[(l+a1-1,r+a1-1) for (l,r) in F2]; al=a1+a2-1
    n+=1
    if not nonnesting(G): bad+=1; continue
    t1=family_target(F1,a1); t2=family_target(F2,a2)
    h1=sum(1 for (l,r) in F1 if l<=a1-1<r); h2=sum(1 for (l,r) in F2 if l<=0<r)
    want=t1+t2-Counter([h1])-Counter([h2])+Counter([h1+h2])
    if family_target(G,al)!=want: bad+=1
    b,c,beta=family_shape(G,al)
    if jumps(skew_perm(b,c,beta))!=want: bad+=1
print("glue lemma random pairs",n,"failures",bad)
