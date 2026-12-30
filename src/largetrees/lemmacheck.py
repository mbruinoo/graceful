# (1) The rule of the three-leg lemma against the exact range and exception conditions, all triples with a <= A.
# (2) Which other triples (a <= b <= c <= 2a, a <= 140) have some arrangement of the same order of blocks.
import sys
from three import plan, find
from verify6 import rule
A=int(sys.argv[1]); n=bad=0
for a in range(1,A+1):
    for b in range(a+1,2*a):
        for c in range(b+6,2*a-4):
            p,q=rule(a,b,c); n+=1; bad+=not plan(a,b,c,p,q)
print("lemma: triples",n,"failures",bad,"(a <=",A,")")
tot=[0]*4; f=[0]*4
for a in range(3,141):
    for b in range(a,2*a+1):
        for c in range(b,2*a+1):
            g=min(b-a,c-b,2*a-c,3); ok=find(a,b,c)
            for h in range(g+1): tot[h]+=1; f[h]+=not ok
print("search: triples with all three gaps >= 0,1,2,3:",tot,"without an arrangement:",f)
