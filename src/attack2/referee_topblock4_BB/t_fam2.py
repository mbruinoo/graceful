from tb import valid, is_split
import fam
bad=[]
for T in list(range(301,1001,7))+[1500,2000,2999]:
    for c in (2,5,8):
        L=fam.H(c,T)
        if not (L and len(L)==2*T+c and valid(T,L) and is_split(L,2*T+c-1)): bad.append((c,T))
print("large T fails:",bad)
bad=[]
for c in (2,3,5,6,8,9):
    f=[n for n in range(0,401) if not fam.cap_ok(c,n)]
    print("cap",c,"standalone invalid for n in",f)
