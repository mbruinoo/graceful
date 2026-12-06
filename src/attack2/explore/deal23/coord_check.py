# Coordinator's check: own checker (stems as (mid, hub, leaves)); placements from the helper's rule builders.
import random
from rules import theorem_F, theorem_G
def mine(stems, sizes):
    V=[0]; L=[]; got=[]
    for mid,hub,lv in stems:
        V+= [mid,hub]+list(lv); L+=[mid, abs(mid-hub)]+[abs(hub-x) for x in lv]; got.append(len(lv))
        if not mid > abs(mid-hub) > max(abs(hub-x) for x in lv): return False  # lengths decrease away from 0
    m=len(L)
    return sorted(V)==list(range(m+1)) and sorted(L)==list(range(1,m+1)) and sorted(got)==sorted(sizes)
rnd=random.Random(11); nF=nG=0
for J in range(10,160,4):
    k=J//2
    for _ in range(5):
        fam=rnd.choice([1,2]); C=sorted(set(range(1,k+1,2)) if fam==1 else {1}|set(range(4,k,2)))
        inner=sorted(rnd.sample(C,rnd.randint(1,min(4,len(C))))); Ns=inner+[J]
        vs=sorted(rnd.sample(range(2,40),len(Ns)),reverse=True); sz=[];prev=0
        for n,v in zip(Ns,vs): sz+=[v]*(n-prev); prev=n
        P=theorem_F(sz); assert P and mine(P,sz),(J,sz); nF+=1
for J in range(7,160,4):
    for _ in range(5):
        top=J-4; inner=sorted(set(rnd.choice([1,3,5]) for _ in range(2)) & set(range(1,top+1)))
        Ns=inner+[J]; vs=sorted(rnd.sample(range(2,40),len(Ns)-1),reverse=True)+[1]; sz=[];prev=0
        for n,v in zip(Ns,vs): sz+=[v]*(n-prev); prev=n
        P=theorem_G(sz)
        if P: assert mine(P,sz),(J,sz); nG+=1
print("F",nF,"G",nG,"all pass")
