import random,bisect
# (w, b, loss = w - sigma) for the branch types with three or more nodes
T={"c":(3,1,1),"p":(3,2,1),"s1":(4,1,1),"s2":(4,2,1),"s3":(4,3,1),"Y":(7,4,2),"A":(8,4,2),"B":(8,5,2)}
def value(order):
    """sigma total + blocks containing a hole; returns (size, W)"""
    W=sum(T[x][0] for x in order)
    S=[];a=0
    for x in order[:-1]: a+=T[x][0]; S.append(a)
    C=0;h=0;loss=0
    for x in order:
        w,b,l=T[x]; loss+=l
        i=bisect.bisect_left(S,C)
        if i<len(S) and S[i]<C+b: h+=1
        C+=b
    return W-loss+h, W
ORD={"small first":lambda m: sorted(m,key=lambda x:(T[x][0],T[x][1])),
     "by b/w down":lambda m: sorted(m,key=lambda x:(-T[x][1]/T[x][0],T[x][0])),
     "by b/w up":lambda m: sorted(m,key=lambda x:(T[x][1]/T[x][0],T[x][0])),
     "b up":lambda m: sorted(m,key=lambda x:(T[x][1],T[x][0])),
     "w up, b down":lambda m: sorted(m,key=lambda x:(T[x][0],-T[x][1])),
     "big first":lambda m: sorted(m,key=lambda x:(-(T[x][0]>4),T[x][0]))}
if __name__=="__main__":
    random.seed(2); keys=list(T)
    worst={k:(9,None) for k in ORD}; wb=(9,None)
    for it in range(20000):
        kinds=random.sample(keys,random.choice([1,2,2,3,3,4]))
        m={k:random.choice([1,2,3,5,8,13,21,40,80,150])*random.choice([1,1,3]) for k in kinds}
        ms=[k for k in m for _ in range(m[k])]
        best=0
        for name,f in ORD.items():
            v,W=value(f(ms)); r=v/(W+1); best=max(best,r)
            if W>=200 and r<worst[name][0]: worst[name]=(r,m)
        W=sum(T[x][0] for x in ms)
        if W>=200 and best<wb[0]: wb=(best,m)
    for k,v in worst.items(): print(k,"%.4f"%v[0],v[1])
    print("best of these orders","%.4f"%wb[0],wb[1])
