# two.py: reads the output of ug2 (tree, dots in u's branch, largest, smallest, found). Pairs (T, v) where no u works; where some / every u with the largest or smallest branch fails
import sys
from collections import defaultdict
D=defaultdict(list)
for l in sys.stdin:
    t,s,mx,mn,f=l.split();D[t].append((int(s),int(mx),int(mn),f=='1'))
A=D.values();q=lambda i,g:sum(not g(f for *x,f in r if x[0]==x[i]) for r in A)
print('pairs',len(D),'(T,v,u)',sum(map(len,A)),'fail',sum(not x[3] for r in A for x in r),'| no u works',sum(not any(x[3] for x in r) for r in A),
 '| largest branch: some fails',q(1,all),'every fails',q(1,any),'| smallest: some fails',q(2,all),'every fails',q(2,any),*[t for t,r in D.items() if not all(x[3] for x in r if x[0]==x[2])][:2])
