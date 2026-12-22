# small.py : (a) Lemma 1 walked on random trees of 30 to 200 nodes; (b) the sentence after "Where it stops" in WRITEUP sec 4, on all lines to 9 nodes
import random; from hang import lines,throats,good
R=random.Random(5); steps=tips=bad=badreading=0
for _ in range(1000):
    n=R.randint(30,200); w=R.choice([1,2,5,n]); par=[-1]+[R.randrange(max(0,i-w),i) for i in range(1,n)]
    ch={i:set() for i in range(n)}
    for i in range(1,n): ch[par[i]].add(i)
    d=len(ch[0])
    while True:
        L=[y for y in ch if y and not ch[y] and par[y]!=0]
        if not L: break
        I=[y for y in L if len(ch[par[y]])>1]; y=R.choice(I or L); ch[par[y]].discard(y); del ch[y]; steps+=1
        bad+=len(ch[0])!=d
        if not I: tips+=1; bad+=any(u and sum(not ch[c] for c in ch[u])>1 for u in ch)
    bad+=len(ch)!=d+1
print('Lemma 1, random: steps',steps,'tip steps',tips,'violations',bad)
def drop(E,xs):
    m=lambda u:u-sum(x<u for x in xs)
    return [(m(a),m(b)) for a,b in E if a not in xs and b not in xs]
leaf=leg=0; ex=[None,None]
for n in range(5,10):
    for E in lines(n):
        if not throats(n,E): continue
        ad={i:[] for i in range(n)}
        for a,b in E: ad[a].append(b); ad[b].append(a)
        for y in range(1,n):
            if len(ad[y])!=1: continue
            p=ad[y][0]
            for xs,q,k in (((y,),p,0),((y,p),[u for u in ad[p] if u!=y][0] if len(ad[p])==2 else 0,1)):
                if q==0 or (k and p==0) or sorted(ad[q])!=sorted([0,xs[-1]]): continue
                F=drop(E,xs); m=n-len(xs)
                if len(ad[0])==m-1: continue                      # T' a star at v
                if good(list(range(m)),F) and throats(m,F):
                    if k: leg+=1
                    else: leaf+=1
                    ex[k]=ex[k] or (n,E,'removed',xs)
print('tip next to v, T prime no star, throat before and after: one leaf',leaf,ex[0],'; leg of 2',leg,ex[1])
