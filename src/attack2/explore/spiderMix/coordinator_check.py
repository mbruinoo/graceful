# Coordinator's own check of Theorem A (split fattening), written from the statement only.
# A deal = list of legs; a leg = list of labels visited (centre 0 not listed).
import itertools, random, sys
def valid(legs):
    labs=[x for l in legs for x in l]; m=len(labs)
    if sorted(labs)!=list(range(1,m+1)): return False
    nums=[]
    for l in legs:
        prev=0; last=10**9
        for x in l:
            c=abs(x-prev)
            if c>=last: return False
            last=c; nums.append(c); prev=x
        if l[0]<=0: return False
    return sorted(nums)==list(range(1,m+1))
def deals(m):  # all valid deals on m edges, as lists of legs (brute force over dealing)
    out=[]
    def rec(c,legs,used):
        if c==0: out.append([l[:] for l in legs]); return
        for i,l in enumerate(legs):
            for s in (1,-1):
                x=l[-1]+s*c
                if 1<=x<=m and x not in used:
                    l.append(x); used.add(x); rec(c-1,legs,used); used.discard(x); l.pop()
        if c not in used:
            legs.append([c]); used.add(c); rec(c-1,legs,used); used.discard(c); legs.pop()
    rec(m,[],set()); return out
def selfsim(I):  # a permutation psi of I with jumps = I, or None
    I=sorted(I); S=set(I)
    def rec(k,img,jumps):
        if k==len(I): return dict(img)
        x=I[k]
        for j in I:
            y=x+j
            if j not in jumps and y in S and y not in img.values():
                img[x]=y; jumps.add(j); r=rec(k+1,img,jumps)
                if r: return r
                del img[x]; jumps.discard(j)
        return None
    return rec(0,{},set())
random.seed(1); tot=0
for m in range(3,7):
    blocks=[[0],[x for x in range(-m,m+1) if x]]
    psis=[selfsim(b) for b in blocks]; assert all(psis),m
    Ds=deals(m); k=2*m+1
    for n in range(2,7):
        Dn=deals(n)
        for _ in range(300):
            S=random.choice(Ds); T=[random.choice(Dn) for b in blocks]
            legs=[l[:] for l in S]
            for b,psi,Tt in zip(blocks,psis,T):
                for i in b:
                    for l in Tt:
                        off=i; new=[]
                        for x in l:
                            new.append(k*x+off); off=psi[off]
                        legs.append(new)
            assert valid(legs),(m,n,S,T); tot+=1
print("split fattening {0} + punctured window: built and verified",tot,"deals, m=3..6, n=2..6, 0 failures")
