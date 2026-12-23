"""Second reader's check of the statements about paths, gluing and Printed.lean, from the English.  python3 printed.py  (seconds)
A path of n nodes: node v = 0..n-1.  Every graceful labelling is found by walking along the path."""
def labellings(n):
    out=[];f=[0]*n
    def go(i,used,le):
        if i==n: out.append(tuple(f));return
        for x in range(n):
            if used>>x&1: continue
            d=abs(x-f[i-1]) if i else 0
            if i and le>>d&1: continue
            f[i]=x;go(i+1,used|1<<x,le|(1<<d if i else 0))
    go(0,0,0);return out
def is_alpha(f):
    n=len(f)
    return n==1 or any(all(min(a,b)<=g<max(a,b) for a,b in zip(f,f[1:])) for g in range(n))
def pos(f):  # positions: count from the end of the line on the node's own side
    n=len(f);low=[min(f[v:v+2] if v+1<n else f[v-1:v+1])==f[v] if n>1 else True for v in range(n)]
    return [x if l else n-1-x for x,l in zip(f,low)]
bad2p=[];bad2r=[];bad3p=[];bad3r=[];ffg=[];alph=[];ends=0;cor=[]
for n in range(1,13):
    L=labellings(n);A=[f for f in L if is_alpha(f)]
    P=[pos(f) for f in A]
    for f,p in zip(A,P):
        ends+= p[0]!=(n+1)//2-1-p[-1] if n%2 else p[0]!=n//2-1-p[-1]
    for v in range(n):
        far=sum((v-w)%2==0 for w in range(n));D={p[v] for p in P}
        G={f[v] for f in L};LA={f[v] for f in A}
        miss=set()
        if n%4==1 and n>1 and v in(0,n-1): miss.add(n//4)
        if n==6 and v in(1,4): miss.add(1)
        pr=miss|({0} if n==5 and v==2 else set()); rp=miss|({0,2} if n==5 and v==2 else set())
        if D!=set(range(far))-pr: bad2p.append((n,v,sorted(D)))
        if D!=set(range(far))-rp: bad2r.append((n,v,sorted(D)))
        big = v%2==0 or n%2==0
        for k in range(n):
            if (n%2==0 or n%12 in(5,9) or big or k!=(n-1)/2) and k not in G: bad3p.append((n,v,k))
            if k not in G: ffg.append((n,v,k))
            if n%2==0 and k not in LA: alph.append((n,v,k))
        if n==5 and v==2: print("centre of the path of 5: labels",sorted(G),"in alpha-labellings",sorted(LA),"positions",sorted(D))
print("path ends, wrong:",ends)
print("Cattell Thm 2 as printed, wrong at (n,v,D):",bad2p,"; repaired:",bad2r)
print("Cattell Thm 3 as printed, wrong at (n,v,label):",bad3p)
print("(nodes,node,label) impossible, n<=12:",ffg)
print("same for alpha-labellings, even number of nodes:",alph)
# Flandrin-Fournier-Germa: E edges, labels 0..E, exceptions E=2 centre 1; E=4 centre 2; E=6 label 3 on the 2nd, 4th, 6th node
print("equals the 1983 exception list:",set(ffg)=={(3,1,1),(5,2,2),(7,1,3),(7,3,3),(7,5,3)})
print("Cattell's sentence with n counting EDGES (labels 0..n) is false too, at even n =",sorted({n-1 for n,_,_ in ffg if (n-1)%2==0}))
# Kotzig 1984 Theorem 5, for forests and for any earlier edges
from itertools import product
def stuck(n,forest):
    bad=0;cnt=0
    for l in range(1,n+1):
        for ch in product(*[range(-1,n-m+1) for m in range(l+1,n+1)]):   # for each longer length: no edge, or its start
            par=list(range(n+1));cyc=False
            def fd(x):
                while par[x]!=x:x=par[x]
                return x
            for m,s in zip(range(l+1,n+1),ch):
                if s>=0:
                    a,b=fd(s),fd(s+m)
                    cyc|=a==b;par[a]=b
            if forest and cyc: continue
            cnt+=1;bad+=all(fd(a)==fd(a+l) for a in range(n-l+1))
    return cnt,bad
for n in range(1,8): print("Kotzig Thm 5, labels 0..%d: (cases, stuck)"%n,"forests",stuck(n,True),"any graph",stuck(n,False))
