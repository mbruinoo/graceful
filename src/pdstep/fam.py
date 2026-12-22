# fam.py KIND ...: rooted trees (root of largest degree) as bracket strings. path A B: every inner node of paths on A..B nodes; comb S L: spine S, teeth of L edges, every spine node of largest degree;
# spider n1 n2 ..: legs; rnd N COUNT DMAX SEED: random trees with largest degree at most DMAX; cubic K: all inner degrees 3, K inner nodes, random COUNT SEED; bin H: complete binary, root of degree 3 version
import sys,random
def enc(A,x,p=-1):
    k=sorted((enc(A,y,x) for y in A[x] if y!=p),key=lambda s:(len(s),s));return '('+''.join(k)+')'
def roots(E):
    n=len(E)+1;A=[[] for _ in range(n)]
    for a,b in E:A[a].append(b);A[b].append(a)
    D=max(map(len,A));return sorted({enc(A,x) for x in range(n) if len(A[x])==D})
def comb(S,L):
    E=[(i,i+1) for i in range(S-1)];n=S
    for i in range(S):
        p=i
        for _ in range(L):E.append((p,n));p=n;n+=1
    return E
def spider(l):
    E=[];n=1
    for a in l:
        p=0
        for _ in range(a):E.append((p,n));p=n;n+=1
    return E
k=sys.argv[1];a=list(map(int,sys.argv[2:]));out=[]
if k=='path':
    for n in range(a[0],a[1]+1):out+=roots([(i,i+1) for i in range(n-1)])
elif k=='comb':out=roots(comb(*a))
elif k=='spider':out=roots(spider(a))
elif k=='rnd':
    N,c,D,s=a;R=random.Random(s)
    for _ in range(c):
        d=[0]*N;E=[]
        for i in range(1,N):
            while 1:
                p=R.randrange(max(0,i-R.choice([1,3,N])),i)
                if d[p]<D-(p>0) or d[p]<D and p==0:break
            E.append((p,i));d[p]+=1;d[i]+=1
        out.append(R.choice(roots(E)))
elif k=='cubic':
    K,c,s=a;R=random.Random(s)
    for _ in range(c):
        E=[(0,1),(0,2),(0,3)];lf=[1,2,3];n=4
        for _ in range(K-1):
            x=lf.pop(R.randrange(len(lf)));E+=[(x,n),(x,n+1)];lf+=[n,n+1];n+=2
        out.append(R.choice(roots(E)))
print('\n'.join(out))
