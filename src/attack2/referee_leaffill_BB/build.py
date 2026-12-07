import sys,random
sys.setrecursionlimit(10000)
def find_perm(n,sums):
    # permutation p of 0..n-1 with {i+p(i)} == sums (set of n distinct values); DFS, most-constrained sum first
    sums=set(sums); assert len(sums)==n
    random.seed(1)
    # assign by sum value: for sum s choose i with p(i)=s-i
    order=sorted(sums,key=lambda s:min(s,2*(n-1)-s)) # extreme sums have few options first
    usedi=[False]*n; usedv=[False]*n; p=[None]*n
    def rec(k):
        if k==len(order): return True
        s=order[k]
        cands=[i for i in range(n) if not usedi[i] and 0<=s-i<n and not usedv[s-i]]
        # least-count heuristic skipped; fine
        for i in cands:
            usedi[i]=usedv[s-i]=True; p[i]=s-i
            if rec(k+1): return True
            usedi[i]=usedv[s-i]=False; p[i]=None
        return False
    assert rec(0); return p
def check_block(m,a,b,legs,leaves):
    N=a+2*b
    labels=[]; lengths=[]
    for f,s in legs:
        d=abs(f-s); assert d<f
        labels+= [f,s]; lengths+=[f,d]
    for x in leaves: labels.append(x); lengths.append(x)
    R=sorted(range(m+1,m+N+1))
    return len(legs)==b and len(leaves)==a and sorted(labels)==R and sorted(lengths)==R
def block(m,a,b):
    # a must be the least a for b<=2m
    if b%2==1:
        j=(b-1)//2; assert j<=m-1
        p=find_perm(2*j+1,range(j,3*j+1))
        legs=[(2*m+2+i+p[i],m+1+i) for i in range(2*j+1)]
    else:
        j=(b-2)//2; assert j<=m-1
        p=find_perm(2*j+2,[x for x in range(j,3*j+3) if x!=2*j+1])
        legs=[(2*m+2+i+p[i],m+1+i) for i in range(2*j+2)]
    used=set(x for l in legs for x in l)
    N=a+2*b
    leaves=[x for x in range(m+1,m+N+1) if x not in used]
    return legs,leaves
cnt=0
M=int(sys.argv[1])
for m in range(1,M+1):
    for b in range(1,2*m+1):
        j=(b-1)//2
        a0=m-j
        for a in (a0,a0+1,a0+2):
            # block for least a, then Step 0: add leaves on top
            legs,leaves=block(m,a0,b)
            for t in range(a-a0): leaves.append(m+a0+2*b+1+t)
            assert check_block(m,a,b,legs,leaves),(m,a,b)
            # also check the inequality is tight: a0 satisfies, a0-1 doesn't
            need=2*m+1+(b%2==0)
            assert 2*a0+b>=need and 2*(a0-1)+b<need
            cnt+=1
    # a=0, b>=2m+1 is Theorem 15.1 (not rebuilt here)
print("blocks checked",cnt)
