# can Lemma W's piece always be chosen with at least 4 nodes on v's colour? (the older Cut lemma wants u >= 4)
import random,th2,lob
rng=random.Random(1)
for name,half in (("001 repeated","001"*10),):
    for a,pos in ((1,'leaf'),):
        w=[int(c) for c in half[::-1]]+[a]+[int(c) for c in half]; k=len(half); T=lob.Tree(w)
        for mb in (0,4):
            W=th2.kappa_labellings(T,k,pos,0,rng,mb)
            v=th2.vnode(T,k,pos)
            print(name,a,pos,"min B_R",mb,None if not W else [(kap,lob.nn(w[k-bl:k+br+1]),sum(1 for u in lab if T.col[u]==T.col[v]),bl,br) for kap,(bl,br,lab) in W])
# random contexts, all five places of v off the spine
import collections
res=collections.Counter(); used=collections.Counter()
import time; t=time.time()
roles=[(1,'leaf'),(2,'mid'),(2,'end'),(3,'child'),(3,'leaf')]
while sum(res.values())<600 and time.time()-t<200:
    a,pos=roles[sum(res.values())%5]
    al=rng.choice([[0,1,2,3],[0,1],[1,3],[0,2],[1,2],[0,3]])
    w=[rng.choice(al) for _ in range(20)]+[a]+[rng.choice(al) for _ in range(20)]
    if not lob.classD(w): continue
    T=lob.Tree(w)
    W=th2.kappa_labellings(T,20,pos,0,rng,4)
    res['ok' if W else 'none']+=1
    W=th2.kappa_labellings(T,20,pos,0,rng,0)
    v=th2.vnode(T,20,pos)
    used[min(sum(1 for u in lab if T.col[u]==T.col[v]) for kap,(bl,br,lab) in W)<4]+=1
print("contexts",dict(res),"| smallest-window choice has u below 4 in",used[True],"of",sum(used.values()))
