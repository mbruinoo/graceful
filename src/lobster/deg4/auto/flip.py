"""python3 -I flip.py < rows of the reversed words > rows of the words.  "T S word q 1 numbers": the same labelled tree read
from its other end (the cap and the far end leaf change places)."""
import sys
H=dict(zip("0123456789abcde",[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3),(1,),(2,),(3,),(0,),()]))
for line in sys.stdin:
    k,s,w,q,g,*f=line.split(); word="e"+w
    blocks=[]; i=0
    for c in word: n=1+sum(j+1 for j in H[c]); blocks.append(f[i:i+n]); i+=n
    assert i==len(f)
    blocks.reverse(); new=word[::-1]                       # first letter e again (the old far end), last letter e (the old cap)
    g_=[x for b in blocks for x in b]
    col=[]; last=None
    for c in new:
        col.append(0 if last is None else 1-col[last]); s0=len(col)-1
        for j in H[c]:
            b=len(col); col.append(1-col[s0]); col+= [col[s0]]*j
        last=s0
    qn=col.count(col[last])-1-int(g_[last])
    print("T S",new[1:],qn,1," ".join(g_))
