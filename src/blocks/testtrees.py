"""Test trees of 20, 30, 40 nodes: 8 caterpillars, 8 spiders with 4 legs, 8 with 3 legs (v first).  The uniform trees and the hard shape of the tournament were fed to shell the same way."""
import random
R=random.Random(1)
def cat(n):
    k=R.randint(3,n//2);h=[0]*k
    for _ in range(n-k):h[R.randrange(k)]+=1
    x=None;v=R.randrange(k);side=[None,None]
    # v at the end of the spine
    for c in reversed(h):x='('+'()'*c+(x or '')+')'
    return x
def leg(l):return '('*l+')'*l
def spider(n,d):
    c=sorted(R.sample(range(1,n-1),d-1));ls=[b-a for a,b in zip([0]+c,c+[n-1])];return '('+''.join(leg(l) for l in sorted(ls))+')'
for n in (20,30,40):
    for _ in range(8):print(cat(n),'caterpillar');print(spider(n,4),'spider4');print(spider(n,3),'spider3')
