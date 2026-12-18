# All ways to insert a leg of L vertices at 0 into the zigzag on a leg of c vertices (brute force over gap choices).
import sys
from itertools import combinations
c,L=int(sys.argv[1]),int(sys.argv[2]); M=c+L
zig=[(c-i//2) if i%2==0 else (i+1)//2 for i in range(c)]
sols=[]
for newset in combinations(range(1,M+1),L):
    ns=set(newset); oldpos=[v for v in range(1,M+1) if v not in ns]; p={0:0}
    for i,v in enumerate(oldpos): p[i+1]=v
    seq=[0]+[p[z] for z in zig]; used={abs(a-b) for a,b in zip(seq,seq[1:])}
    if len(used)<c: continue
    need=set(range(1,M+1))-used
    def rec(path,left,need):
        if not left: sols.append((seq[1:],path[1:])); return
        for v in list(left):
            d=abs(v-path[-1])
            if d in need: rec(path+[v],left-{v},need-{d})
    rec([0],ns,need)
print('c=%d L=%d: %d inserts'%(c,L,len(sols)))
for s in sols[:int(sys.argv[3]) if len(sys.argv)>3 else 12]: print('  old leg',s[0],' new leg',s[1])
