"""Check the two worked examples printed in the REPORT against the referee's builder,
and list the points that the families' extended (lengths >= 0) ranges add beyond the
theorems and the earlier cases."""
from families import famA, famB, famD, famE, build
ex = {(7,3): "15 14 13 12 2 1 5 4 3 11 10 18 17 16 20 19 9 8 7 6",
      (11,2): "17 16 15 26 25 24 4 6 5 20 19 18 14 13 9 8 7 22 21 23 3 2 1 12 11 10"}
_,n,b = famA(3,3); print("F(7,3) via A, k=3:", build(b,n)[2][1:] == list(map(int, ex[(7,3)].split())))
_,n,b = famB(5,2); print("F(11,2) via B, k=5:", build(b,n)[2][1:] == list(map(int, ex[(11,2)].split())))
def earlier(p,q): return p==0 or q in (p,p+1) or p in (2*q-2,2*q-1,2*q) or q==1
def thm(p,q): return (p%2==1 and p>=2*q-1) or (p%2==0 and (p>=6*q-2 or (2*q<=p and 3*p<=8*q-8)))
new=[]
for q in range(1,61):
    for p in (6*q-4, 8*q-6): 
        if p>=0 and not thm(p,q) and not earlier(p,q): new.append((p,q,"D"))
    if q%3==0:
        p=(8*q-6)//3
        if not thm(p,q) and not earlier(p,q): new.append((p,q,"E"))
print("new points from extended D/E ranges (q<=60):", len(new), new[:12])
