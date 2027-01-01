# Referee A: finite pieces of long_stretches_number.md, written from the text (sections 3.1, 3.2, 4, 6.2, 6.3).
import random
from math import comb
from collections import Counter
random.seed(77)
# section 4: table, all 3^v line choices for v=1,3,5,7; random for larger v
TAB={'keep':("02356","10437","21548"),'exch':("01427","13556","20348"),'trade':("027","1031556","23448")}
want={'keep':(6,7,8),'exch':(7,6,8),'trade':(7,6,8)}; gain={'keep':(4,4,4),'exch':(4,4,4),'trade':(2,6,4)}
for n,l in TAB.items():
    assert tuple(int(s[-1]) for s in l)==want[n] and tuple(len(s)-1 for s in l)==gain[n]
def test(v,ch):
    a=(v-1)//2;k=(3*v+1)//2; S=[];X=[];Y=[]
    assert 2*k-1==3*v and (k%3==2)
    for t,n in enumerate(ch):
        u=(t+a)%v
        for s in TAB[n]:
            pl=[int(c)*v+(u if q&1 else t) for q,c in enumerate(s)]
            X+=pl[::2];Y+=pl[1::2]
            # local sums: old marks at block 0..2 of X; consecutive sums start at k-1 (text: sums k-1.. per pass)
            S+=[x+y-(k-1) for x,y in zip(pl,pl[1:])]
    assert sorted(S)==list(range(12*v)) and sorted(X)==list(range(9*v)) and sorted(Y)==list(range(6*v))
from itertools import product
for v in (1,3,5,7):
    for ch in product(TAB,repeat=v): test(v,ch)
for v in range(9,202,2):
    for _ in range(5): test(v,[random.choice(list(TAB)) for _ in range(v)])
# shift admissible
for k in range(2,300):
    p=2*k-1; assert sorted(i+(i+k-1)%p for i in range(p))==list(range(k-1,3*k-2))
# load 1
for n in range(1,40):
    for a in range(-n,n+1):
        assert sum(max(abs(a),abs(y),abs(a+y)) for y in range(-n,n+1) if abs(a+y)<=n)==n*(n+1)
# (I3)
C2=lambda x:x*(x-1)//2
for k in range(1,60):
    for D in range(-20,21):
        for V in (200,333): 
            U=V+k-1+D; assert C2(U)+C2(U-2*k+1)+2*C2(V)-C2(U+V-k)==k*(k-1)+C2(D)
# W(b0) for the squares: page q0^2-d0(d0-1)/2, the paper's printed a*b0-d0^2
dif=0
for a in range(1,40,4):
    for l in range(1,8):
        d=(a-1)//2;b=a*l*l
        W=4*sum(b-j for j in range(b))-sum(2*b-z for z in range(d,2*b))
        assert W==a*b-d*(d-1)//2; dif+= W!=a*b-d*d
print("finite: all hold; W(b0) differs from a*b0-d0^2 in",dif,"of 70 cases")
