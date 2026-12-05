"""Per depth j: how many used-sets S carry each prefix tree; greedy cover size.
Usage: python3 carry.py dumpfile n"""
import sys
from collections import defaultdict
fn,n=sys.argv[1],int(sys.argv[2]); m=n-1
canon={}; byj=defaultdict(dict)
for line in open(fn):
    p=line.split()
    if p[0]=='T': canon[int(p[1])]=p[2]
    elif p[0]=='J': byj[int(p[1])][int(p[2])]=set(map(int,p[4:]))
def pic(S): return ''.join('#' if S>>c&1 else '.' for c in range(m+1))
print("n=%d  j  #S  trees  min#S-per-tree  trees-with-1-S  greedy-cover"%n)
for j in sorted(byj):
    D=byj[j]; cnt=defaultdict(int)
    for S,ts in D.items():
        for t in ts: cnt[t]+=1
    mn=min(cnt.values()); one=[t for t in cnt if cnt[t]==1]
    left=set(cnt); cover=0
    while left:
        S=max(D,key=lambda S:len(D[S]&left)); left-=D[S]; cover+=1
    print("     %2d %4d %5d %8d %10d %10d"%(j,len(D),len(cnt),mn,len(one),cover))
    if j==n-3 or j==(n-2)//2:
        for t in one[:3]:
            S=[S for S in D if t in D[S]][0]; print("        only at",pic(S),canon[t])
