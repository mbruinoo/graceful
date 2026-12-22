# Referee A, own code. (1) by search: graceful lines of a path with v an end on slot 0. (2) longest loop of the zigzag against the order of 2 up to sign.
def count(n):
    found=[]
    def go(seq,used,lens):
        if len(seq)==n: found.append(tuple(seq)); return
        for y in range(1,n):
            if y not in used and abs(y-seq[-1]) not in lens: go(seq+[y],used|{y},lens|{abs(y-seq[-1])})
    go([0],{0},frozenset()); return found
def zig(N): 
    s=[];a,b=0,N
    while a<=b:
        s.append(a);a+=1
        if a<=b: s.append(b);b-=1
    return s
def loops(N):
    s=zig(N);pi={s[i]:abs(s[i]-s[i-1]) for i in range(1,N+1)};assert sorted(pi.values())==list(range(1,N+1))
    seen=set();L=[]
    for c in pi:
        k=0
        while c not in seen: seen.add(c);c=pi[c];k+=1
        if k:L.append(k)
    return L
def order(M):
    k=1;x=2%M
    while x not in(1%M,M-1): x=2*x%M;k+=1
    return k
for n in range(2,13):
    f=count(n);assert f==[tuple(zig(n-1))],(n,f)
print("one line only, the zigzag: 2..12 nodes")
low=[]
for N in range(2,1500):
    k=max(loops(N));assert k==order(2*N-1),N
    lb=next(j for j in range(1,99) if 2**j>=2*N-2);assert k>=lb
    if k==lb: low.append(N)
print("longest loop = order up to sign, N=2..1499; meets ceil(1+log2(N-1)) at N =",low)
for s in range(0,9): print("N=2^%d"%s,"order",order(2**(s+1)-1) if s else 'none', "| N=2^s+1:",order(2**(s+1)+1))
for s in range(1,9):
    M=5**s;N=(M+1)//2;k=order(M);assert k==2*5**(s-1);print("5^%d N=%d k=%d k/N=%.4f"%(s,N,k,k/N))
print("k=N-1 (one loop and the fixed slot N):",[N for N in range(2,60) if order(2*N-1)==N-1])
