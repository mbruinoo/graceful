# maxroot.py: edge lists on stdin -> bracket strings rooted at every class of dots of largest degree (tab: tree index)
import sys
from split_lib import enc
sys.setrecursionlimit(9999)
for i,s in enumerate(sys.stdin):
    E=[tuple(map(int,e.split('-'))) for e in s.split()]
    if not E: continue
    A=[[] for _ in range(len(E)+1)]
    for a,b in E:A[a].append(b);A[b].append(a)
    D=max(map(len,A))
    for t in {enc(A,x) for x in range(len(A)) if len(A[x])==D}: print(t,i,sep='\t')
