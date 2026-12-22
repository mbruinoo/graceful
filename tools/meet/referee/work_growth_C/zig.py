"""Upper side: the zigzag 0,N,1,N-1,..., its loop lengths, and the extra leaf on slot N+1 (own code, from the definition)."""
def zig(N):
    p=[None]*(N+1); p[0]=0; x,s=0,1
    for d in range(N,0,-1): y=x+s*d; p[y]=x; x=y; s=-s
    return p
def loops(p):
    N=len(p)-1; pi={c:abs(c-p[c]) for c in range(1,N+1)}; assert sorted(pi.values())==list(range(1,N+1))
    s=set(); L=[]
    for c in pi:
        l=0
        while c not in s: s.add(c); c=pi[c]; l+=1
        if l: L.append(l)
    return pi,L
def order(M):
    x=2%M; r=1
    while x not in (1%M,M-1): x=2*x%M; r+=1
    return r
for N in range(1,1200):
    pi,L=loops(zig(N)); M=2*N-1
    for c in pi: assert (2*pi[c]-1-2*(2*c-1))%M==0 or (2*pi[c]-1+2*(2*c-1))%M==0
    assert max(L)==order(M) and all(order(M)%l==0 for l in L)
print("zigzag: pi doubles 2c-1 up to sign mod 2N-1, longest = least r with 2^r = +-1, all lengths divide it: N = 1..1199")
r=[(s,max(loops(zig(2**s))[1])) for s in range(0,17)]; print("N = 2^s, longest:",r); assert all(m==s+1 for s,m in r if s>1)
for s in range(1,15):
    p=zig(2**s)+[0]; d=[0]*len(p)
    for c in range(1,len(p)): d[c]+=1; d[p[c]]+=1
    assert max(loops(p)[1])<=s+1 and max(d)==2 and d[0]==2
print("extra leaf on slot 2^s+1: a path on 2^s+2 nodes, v next to its end, longest at most s+1: s = 1..14")
