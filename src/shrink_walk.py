# Walk with the author's one-clash rule on a random tree (18 Dec 2026): single-dot moves or swaps, never lengthen, at most one clash.
# usage: python3 shrink_walk.py N SEED [IDLE_LIMIT]; prints where it stops and a playground link fragment.
import random, sys
from collections import Counter
n=int(sys.argv[1]); seed=int(sys.argv[2]); R=random.Random(seed); m=n-1
E=[(R.randrange(i),i) for i in range(1,n)]
par={b:a for a,b in E}
def cl(p):
    c=Counter(abs(p[a]-p[b]) for a,b in E); return sum(v-1 for v in c.values())
pos=[0]*n; used=set(); mx=0
for v in range(1,n):
    p=mx+1+R.randrange(3)
    while abs(p-pos[par[v]]) in used: p+=1
    used.add(abs(p-pos[par[v]])); pos[v]=p; mx=p
def norm(q):
    mn=min(q); return [x-mn for x in q]
cur=pos; K=max(cur); steps=0; idle=0
while K>m or cl(cur):
    steps+=1
    if idle>int(sys.argv[3]) if len(sys.argv)>3 else idle>60000: break
    v=R.randrange(n); t=R.randrange(-1,K+2)
    if t==cur[v]: continue
    q=cur[:]
    if t in cur: q[cur.index(t)]=cur[v]
    q[v]=t; q=norm(q); k2=max(q); c2=cl(q)
    if len(set(q))<n or k2>K or c2>1: continue
    if k2<K or c2<cl(cur): idle=0
    else: idle+=1
    cur=q; K=k2
print('n=%d seed=%d: stopped at span %d (tight %d), clashes %d, after %d tries'%(n,seed,K,m,cl(cur),steps))
print('#e='+'.'.join('%d-%d'%e for e in E)+'&p='+'.'.join(map(str,cur))+'&k=%d'%K)
