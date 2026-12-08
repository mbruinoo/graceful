# Section 3: graft per Theorem G / PROOF.txt, tracking where c ends up.
import sys
from check import *
def top_insert(E,m):   # new label m+1 joined to label 0 (gap m+1, r=m+1, receiver g-r=0)
    return E+[(0,m+1)], m+1
def bot_insert(E,m):   # gap 0: shift up, new label 0 joined to old label m (receiver g+r-1=m)
    E2=[(a+1,b+1) for a,b in E]
    return E2+[(0,m+1)], m+1   # old m is now m+1; new bracket 0..m+1 length m+1
def build(beta,s,k):
    if k%2==1: p=(k-1)//2; E,m,_=labelling(s,p); c=0; extra_u=False
    else: p=(k-2)//2; E,m,_=labelling(s,p); extra_u=True
    c=0
    for _ in range(beta-1):
        E,m=top_insert(E,m)
    if extra_u:
        E,m=top_insert(E,m)      # u at label m, adjacent to c (label 0)
        for _ in range(s):
            E,m=bot_insert(E,m); c+=1   # leaf of u (top end); everything shifts
    return E,m,c
def shape_ok(E,m,c,beta,s,k):
    d=deg_of(E)
    if d[c]!=beta+k: return False
    nb=[b if a==c else a for a,b in E if c in (a,b)]
    return sorted(d[v] for v in nb)==[1]*beta+[s+1]*k and sum(1 for v in d if d[v]==1)==beta+s*k and len(E)==m
if __name__=='__main__':
    bad=[]
    for beta in range(1,4):
        for s in range(1,5):
            for k in range(1,13):
                E,m,c=build(beta,s,k)
                assert graceful(E,m) and shape_ok(E,m,c,beta,s,k),(beta,s,k)
                if c!=0: bad.append((beta,s,k,c))
    print('all graceful & right shape; cases with c not at 0 after the graft:',len(bad)); print(bad[:12])
