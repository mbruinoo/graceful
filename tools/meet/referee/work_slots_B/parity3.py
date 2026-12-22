"""Hand proof, checked: at most 3 edges at a node. A side is E (all degree 2), O (all odd) or M (mixed).
Explicit balanced placements are built as in the report and tested; E+O with f = 0 mod 4 is the only failure."""
import sys,itertools
from degdata import side
def claims(f,a1,a2,a3):
    S=set(side(f,a2,a3)[0])                       # doubled distances: 'value v' is 2v here
    kind="E" if a2==f else "O" if a2==0 else "M"
    if kind=="E": assert S=={0}
    if kind=="O": assert (0 in S)==(a3*(f-1)%2==0) and (0 in S or {2,-2}<=S) 
    if kind=="M":
        if f%2: assert {2,-2}<=S and ((0 in S)==(not(a1==a3==1)))
        elif a2%2==0: assert {2,-2}<=S
        else: assert {1,-1}<=S
    return kind
c=0
for f in range(1,int(sys.argv[1])+1):
    for a2 in range(f+1):
        for a3 in range(f-a2+1): claims(f,f-a2-a3,a2,a3); c+=1
print("sides checked",c,"all claims hold")
