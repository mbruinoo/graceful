"""Half (B), coarse third program: structured trees, find a listed piece (no labelling)."""
import random,itertools,time,collections
from mine import *
load(int(__import__('os').environ.get('K','6')));rng=random.Random(7)
def rooted(n):   # all rooted trees with n nodes, as strings
    if n==1:return ['()']
    out=set()
    def parts(rem,least):
        if rem==0:yield [];return
        for s in range(1,rem+1):
            for t in rooted(s):
                if (s,t)>=least:
                    for r in parts(rem-s,(s,t)):yield [t]+r
    for p in parts(n-1,(0,'')):out.add('('+''.join(sorted(p))+')')
    return sorted(out)
def add(adj,p,s):
    a=len(adj);adj.append([p]);adj[p].append(a)
    for c in kids(s):add(adj,a,c)
    return a
def size(s):return len(s)//2
cnt=collections.Counter();bad=[]
def test(adj,fam):
    m=len(adj)-1
    if m<int(__import__('os').environ.get('K','6')) or m>200:return
    cnt[fam]+=1
    if find(T(adj),rng) is None:bad.append((fam,m,adj));print('NOPIECE',fam,m,adj)
SH=[s for n in range(1,8) for s in rooted(n)]
t0=time.time()
# m copies of one branch at a node
for s in SH:
    for m in range(1,200//size(s)+1):
        adj=[[]]
        for _ in range(m):add(adj,0,s)
        test(adj,'copies')
# two kinds of branch at a node
for s,t in itertools.combinations([s for s in SH if size(s)<=5],2):
    for a in (1,2,3,4,5,6,7,11,13,25):
        for b in (1,2,3,4,5,6,7,11,13,25):
            adj=[[]]
            for _ in range(a):add(adj,0,s)
            for _ in range(b):add(adj,0,t)
            test(adj,'two-branch')
# spiders: every partition shape with up to four leg lengths
for L in itertools.combinations(range(1,9),3):
    for ms in itertools.product(range(0,8),repeat=3):
        adj=[[]]
        for l,m in zip(L,ms):
            for _ in range(m):add(adj,0,'('*l+')'*l)
        test(adj,'spider')
# spines with a periodic decoration; optional different ends
S5=[s for s in SH if size(s)<=4]
decs=[()]+[(s,) for s in S5]+[(s,s) for s in S5]
for d,period,length,end in itertools.product(decs,(1,2,3,4,5,6),(2,5,11,30),decs):
    adj=[[]];last=0
    for e in end:add(adj,0,e)
    for i in range(1,length):
        adj.append([last]);adj[last].append(len(adj)-1);last=len(adj)-1
        if i%period==0:
            for e in d:add(adj,last,e)
    for e in end:add(adj,last,e)
    test(adj,'spine')
# a node carrying m copies of a star / broom, and two such nodes joined by a path
stars=['('+'()'*r+')' for r in range(1,13)]+['('*h+'()'*r+')'*h for h in (2,3,5) for r in (2,3,4,5)]
for s in stars:
    for m in range(1,12):
        for path in (0,1,2,5):
            for m2 in (0,m,5):
                adj=[[]]
                for _ in range(m):add(adj,0,s)
                last=0
                for i in range(path):
                    adj.append([last]);adj[last].append(len(adj)-1);last=len(adj)-1
                for _ in range(m2):add(adj,last,s)
                test(adj,'stars')
print(dict(cnt),'total',sum(cnt.values()),'without piece',len(bad),int(time.time()-t0),'s')
