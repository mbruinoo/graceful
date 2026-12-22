# fam.py KIND N COUNT SEED: COUNT trees on N nodes made to hurt PD, each rooted at a random node of largest degree
#  heavy4 / heavy5 (not in 'all': v with 4 / 5 branches of similar size, none a single leaf)
#  uniform (random labelled tree), attach (random attachment), deg3 / deg4 / deg5 (random, degree capped), cubic / reg4 (every inner node of degree 3 / 4 except at most one),
#  classes (random cubic trees, the one with most leaf classes out of 200), lobster, comb (teeth of 1 to 4 edges at random), comb2 (all teeth 2 edges, spine as long as fits),
#  spider (5 to 9 legs, lengths as different as fit), spiderlong (legs 1, 2, 3, ... as many as fit, the rest on one leg), thin6 / thin10 (6 / 10 leaves, long bare paths)
import sys,random
from pdlib import *
def prufer(n,R):
    P=[R.randrange(n) for _ in range(n-2)];d=[1]*n
    for x in P: d[x]+=1
    E=[]
    for x in P:
        l=next(i for i in range(n) if d[i]==1);E.append((l,x));d[l]=0;d[x]-=1
    a,b=[i for i in range(n) if d[i]==1];return E+[(a,b)]
def attach(n,R,D=10**9):
    E=[];d=[0]*n
    for x in range(1,n):
        p=R.choice([y for y in range(x) if d[y]<D]);E.append((p,x));d[p]+=1;d[x]+=1
    return E
def regular(n,R,D):
    E=[(0,i) for i in range(1,D+1)];L=list(range(1,D+1));k=D+1
    while k<n:
        i=R.randrange(len(L)) if R.random()<.6 else -1
        x=L.pop(i)
        for _ in range(min(D-1,n-k)): E.append((x,k));L.append(k);k+=1
    return E
def legs(ls):
    E=[];k=1
    for l in ls:
        p=0
        for _ in range(l): E.append((p,k));p=k;k+=1
    return E
def tooth(E,x,l,k):
    for _ in range(l): E.append((x,k));x=k;k+=1
    return k
def make(kind,n,R):
    if kind=='uniform': return prufer(n,R)
    if kind=='attach': return attach(n,R)
    if kind[:3]=='deg': return attach(n,R,int(kind[3:]))
    if kind[:5]=='heavy': return heavy(n,R,int(kind[5:]))
    if kind=='cubic': return regular(n,R,3)
    if kind=='reg4': return regular(n,R,4)
    if kind=='classes': return max((regular(n,R,3) for _ in range(200)),key=lambda E:len(classes(parse(canon(E,0)))))
    if kind=='lobster':
        s=R.randint(n//5,n//2);E=[(i,i+1) for i in range(s-1)];k=s;M=[]
        while k<n:
            p=R.choice(M) if M and R.random()<.5 else R.randrange(s)
            E.append((p,k))
            if p<s: M.append(k)
            k+=1
        return E
    if kind=='comb':
        E=[];k=0;prev=None
        while k<n:
            x=k;k+=1
            if prev is not None: E.append((prev,x))
            prev=x;k=tooth(E,x,min(R.randint(1,4),n-k),k)
        return E
    if kind=='comb2':
        s=n//3;E=[(i,i+1) for i in range(s-1)];k=s
        for i in range(s): k=tooth(E,i,2,k)
        while k<n: E.append((s-1 if k==3*s else k-1,k));k+=1
        return E
    if kind=='spider':
        q=[l for l in range(5,10) if l*(l+1)//2<=n-1];l=R.choice(q)
        while True:
            c=sorted(R.sample(range(1,n-1),l-1));ls=[b-a for a,b in zip([0]+c,c+[n-1])]
            if len(set(ls))==l or l*(l+1)//2>.6*n: return legs(ls)
    if kind=='spiderlong':
        k=1
        while (k+1)*(k+2)//2<=n-1: k+=1
        k-=R.randint(0,2);ls=list(range(1,k+1));r=n-1-sum(ls);ls[-1]+=r;return legs(ls)
    if kind[:4]=='thin':
        K=int(kind[4:]);E=[(0,1),(0,2),(0,3)];k=4;L=3
        while L<K:
            if R.random()<.35: a=R.choice(sorted({a for a,b in E}))
            else:
                i=R.randrange(len(E));x,y=E[i];a=k;k+=1;E[i]=(x,a);E.append((a,y))
            E.append((a,k));k+=1;L+=1
        while k<n:
            i=R.randrange(len(E)) if R.random()<.5 else R.randrange(min(4,len(E)));x,y=E[i];E[i]=(x,k);E.append((k,y));k+=1
        return E
def heavy(n,R,D):                                    # v with D branches of 2 or more nodes, sizes as even as chance allows, no node of degree above D
    while True:
        c=sorted(R.sample(range(1,n-1),D-1));z=[b-a for a,b in zip([0]+c,c+[n-1])]
        if min(z)>=2 and max(z)<=2*(n-1)/D: break
    E=[];k=1
    for m in z:
        r=k;d={r:1};E.append((0,r));k+=1
        for _ in range(m-1): p=R.choice([y for y in d if d[y]<D]);E.append((p,k));d[p]+=1;d[k]=1;k+=1
    return E
KINDS='uniform attach deg3 deg4 deg5 cubic reg4 classes lobster comb comb2 spider spiderlong thin6 thin10'.split()
if __name__=='__main__':
    kind,N,C,S=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    for k in (KINDS if kind=='all' else [kind]):
        R=random.Random(f'{k} {N} {S}');out={}
        for _ in range(20*C):
            E=make(k,N,R);assert len(E)==N-1,(k,len(E))
            d=[0]*N
            for a,b in E: d[a]+=1;d[b]+=1
            v=R.choice([x for x in range(N) if d[x]==max(d)]);out.setdefault(canon(E,v),None)
            if len(out)==C: break
        for t in out: print(t,k)
