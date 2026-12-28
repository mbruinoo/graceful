from sat import *
L=listed(); found={}; lab=0; bad=[]
maxn=0
for l in open('missed27.txt'):
    w,n=l.split(); n=int(n)
    m,E=tree_of_word(w); assert m==n
    c=canon(adj_of(m,E))
    if alpha(m,E) is None:
        found[c]=n
        if c not in L: bad.append(w)
    else:
        lab+=1; assert c not in L; maxn=max(maxn,n)
print("missed words labelled by SAT:",lab,"(largest",maxn,"nodes); distinct trees with none:",len(found),"; listed in class:",len(L))
print("none but not listed:",bad)
print("listed but not found by me:",[L[c] for c in L if c not in found])
