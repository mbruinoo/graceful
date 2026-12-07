from tb import *
fam = {'B1':lambda m:B1(m),'B2':B2,'B3':B3,'B4':B4,'B5':B5}
kf = {'B1':lambda m:2*m+1,'B2':lambda m:2*m+2,'B3':lambda m:3*m+2,'B4':lambda m:4*m+1,'B5':lambda m:4*m+2}
bad=[]
for n,f in fam.items():
    for m in range(1,201):
        if n=='B3' and m%2==0: continue
        legs=f(m)
        if len(legs)!=kf[n](m) or not check(m,legs): bad.append((n,m,len(legs)))
print('failures',bad)
# B3 with other r
bad=[]
for m in range(1,201,2):
    for r in [(m-1)//2,(m+1)//2]:
        if not check(m,B3(m,r)): bad.append((m,r))
print('B3 r variants fail',bad)
# B3 even m
print('B3 even m (r=(m+1)//2 floor):',[m for m in range(2,12,2) if False])
# splits
for n,f in fam.items():
    for m in [1,2,3,4,5,7,10]:
        if n=='B3' and m%2==0: continue
        print(n,m,len(f(m)),splits(m,f(m)))
