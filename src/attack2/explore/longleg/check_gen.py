# General-short-legs test of the Doubling Lemma: legs (b, l1, l2, ...) at offset m, leg 0 long.
# s = S - m (S = total short length). For every X with X >= max(c1,r1,m+1) and a prefix edge of
# depth >= 2X+s+1: check holes(<= 2X+s+m) >= nonwall(<=X) + m. Also check nonwall(<=X) <= s whenever the
# prefix has an edge of depth >= 2X+s+1 (coverage), and the turning claim for i <= 2*floor((N-2s)/3).
import sys,subprocess
m=int(sys.argv[1]); legs=list(map(int,sys.argv[2:])); b=legs[0]; S=sum(legs[1:]); N=b+S; s=S-m
col=lambda r:N+1-r; pos=lambda x:min(x,col(x))
def dep(u,v): lo,hi=min(u,v),max(u,v); return lo+col(hi)
out=subprocess.run(['./enum2',str(m),'100000']+list(map(str,legs)),capture_output=True,text=True).stdout
nb=ne=nc=0; bad=[]; minsl=None; k0=(N-2*s)//3
for line in out.splitlines():
    if not line.startswith('A:'): continue
    A=list(map(int,line[2:].split('|')[0].split())); nb+=1
    d=[None,None]+[dep(A[i-2],A[i-1]) for i in range(2,b+1)]
    if any(d[i]>i+s for i in range(2,b+1)): bad.append('a')
    if N>2*S-m+1 and not A[1]<A[0]: bad.append('b')
    for i in range(2,min(2*k0,b-1)+1):
        if not (A[i-2]-A[i-1])*(A[i]-A[i-1])>0: bad.append(('c',i))
    T=2
    while T<b and (A[T-2]-A[T-1])*(A[T]-A[T-1])>0: T+=1
    if A[1]>A[0]: continue
    pre=set(A[:T]); Aset=set(A)
    holes=[pos(x) for x in range(1,N+1) if x not in Aset]; nonwall=[pos(x) for x in range(1,N+1) if x not in pre]
    X0=max(col(A[0]),A[1],m+1); X=X0
    while 2*X+s+1<=d[T]:
        nX=sum(1 for p in nonwall if p<=X); nc+=1
        if nX>s: bad.append(('cov',X))
        if True:  # final form of the lemma: only prefix coverage is assumed
            ne+=1; sl=sum(1 for p in holes if p<=2*X+s+m)-nX-m
            minsl=sl if minsl is None else min(minsl,sl)
            if sl<0: bad.append(('lemma',X,sl))
        X+=1
print(f'm={m} legs={legs} N={N}: {nb} blocks, {ne} lemma checks (min slack {minsl}), {nc} coverage checks, violations {bad[:4]} ({len(bad)})')
