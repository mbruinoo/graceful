import sys
sys.path.insert(0,'.')
from rows import *
from bases import base
out=[]
# F: which single rows R_N (odd N) and Y_N (even N) fit inside F, per J
for J in [10,14,18,26,50]:
    k=J//2; F=set(range(-(k+1),k+1))-{-k,-1}
    okR=[N for N in range(1,J+1,2) if set(jumps(rev(N)))<=F]
    okY=[N for N in range(4,J+1,2) if set(jumps(Y(N)))<=F]
    print('J',J,'k',k,'R_N inside F for odd N <=',max(okR),'(claim k=%d)'%k,' Y_N inside F up to',max(okY),'(claim k-1=%d)'%(k-1))
# G: windows inside S'
for J in [7,11,15,27]:
    k=(J-1)//2; S=set(range(-(k+1),k+1))-{-(k-1)}
    okN=[N for N in range(1,J+1) if set(jumps(window((N-1)//2,True) if N%2 else window(N//2,False)))<=S]
    print('J',J,'k',k,'windows N inside S\' :',okN,' claim N<=J-4=%d'%(J-4))
# build-failure for just-outside sizes
def tryF(J,v):
    try:
        r=thmF(J,v)
        return 'hyp fails (no build)' if r is None else ('built',check(r[0],v))
    except ConstructionError as e: return 'ConstructionError '+str(e)
print(tryF(10,[2]*5+[3]*5))     # N_1=5 ok (a)
print(tryF(10,[4]*7+[2]*3))     # N_1=7 > k : hypothesis fails
# force a row outside
st=base(10,2); 
try:
    apply_rows(st,20,10,[rev(7)])
except ConstructionError as e: print('R_7 at J=10:',e)
try:
    apply_rows(st,20,10,[Y(6)])
except ConstructionError as e: print('Y_6 at J=10 (N=k+1):',e)
