"""Zigzag path 0,N,1,N-1,2,... with v at its end on slot 0: longest cycle of pi, against the order of 2 mod 2N-1 up to sign."""
def longest(N):
    seq=[]; a,b=0,N
    while a<=b: seq+= [a] if a==b else [a,b]; a+=1; b-=1
    pi={c:abs(c-p) for p,c in zip(seq,seq[1:])}; assert sorted(pi.values())==list(range(1,N+1))
    seen=set(); m=0
    for c in pi:
        q=0
        while c not in seen: seen.add(c); c=pi[c]; q+=1
        m=max(m,q)
    return m
def order(M):
    x=2%M; r=1
    while x not in (1,M-1): x=2*x%M; r+=1
    return r
assert all(longest(N)==order(2*N-1) for N in range(2,1500))
print("agrees for N=2..1499;  N=2^s and 2^s+1:",[(N,longest(N)) for s in range(2,15) for N in (2**s,2**s+1)])
