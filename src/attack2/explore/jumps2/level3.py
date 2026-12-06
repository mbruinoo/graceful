# Level formulation of skew shapes with rows of width <= 3 (Proposition L3 in REPORT).
# Find: order h_1..h_a of P, levels x_0=0,...,x_a=0, mu_i=max(0,x_{i-1}+x_i-h_i),
# u_i=max(0,h_i-x_{i-1}-x_i), with mu_i+mu_{i+1}<=x_i (mu_0=mu_{a+1}=0), sum mu=q3, sum u=q1.
# Then build the interval family and check it via Lemma 21.11 (permutation, jumps).
import sys
from functools import lru_cache
from collections import Counter
def solve(P,q1,q2,q3,step1=False):
    C=Counter(P); vals=sorted(C); a=len(P)
    @lru_cache(None)
    def go(x,mu,cnt,r1,r3):
        # x = current boundary level, mu = mu of the previous cell; cnt remaining
        if sum(cnt)==0:
            return () if (x==0 and r1==0 and r3==0) else None
        last=sum(cnt)==1
        for k,h in enumerate(vals):
            if not cnt[k]: continue
            c2=list(cnt); c2[k]-=1; c2=tuple(c2)
            rng=[0] if last else range(0,h+1)
            for x2 in rng:
                if step1 and abs(x2-x)>1: continue
                e=h-x-x2
                m=max(0,-e); u=max(0,e)
                if m>min(x,x2) or mu+m>x or m>r3 or u>r1: continue
                r=go(x2,m,c2,r1-u,r3-m)
                if r is not None: return ((h,x2,m,u),)+r
        return None
    return go(0,0,tuple(C[v] for v in vals),q1,q3)

def build(sol):
    # returns list of intervals (l,r) over cells 0..a-1
    a=len(sol); xs=[0]+[s[1] for s in sol]; mus=[s[2] for s in sol]+[0]; us=[s[3] for s in sol]
    iv=[]
    for i in range(a):            # cell i (0-based); boundary i+1 between cell i and i+1 has level xs[i+1]
        iv+= [(i,i+1)]*us[i]
        B=mus[i+1]                # len3 starting at i has middle i+1
        A=xs[i+1]-mus[i]-mus[i+1]   # len2 starting at i
        assert A>=0 and B>=0
        iv+= [(i,i+2)]*A + [(i,i+3)]*B
    return iv

def lemma_perm(iv,a):
    # Lemma 21.11: intervals sorted by (l,r) are rows; columns = cells.
    iv=sorted(iv); beta=len(iv)
    for (l1,r1),(l2,r2) in zip(iv,iv[1:]): assert r1<=r2, "nesting"
    b=[sum(1 for (l,r) in iv if r<=c) for c in range(a)]   # column c spans rows [b_c, c_c)
    c=[sum(1 for (l,r) in iv if l<=c) for c in range(a)]
    D=a+beta; rho=[0]*(D+1)
    for i in range(a):
        s=i+1+b[i]; t=i+1+c[i]; rho[s]=t
    for y in range(beta):
        xy=y+1+sum(1 for bi in b if bi<=y); ly=y+1+sum(1 for ci in c if ci<=y); rho[xy]=ly
    assert sorted(rho[1:])==list(range(1,D+1))
    return rho

if __name__=="__main__":
    step1='step1' in sys.argv
    for l in sys.stdin:
        x=list(map(int,l.split()))[1:]
        P=[v for v in x if v>0]; N=Counter(-v for v in x if v<0)
        assert max(N)<=3
        sol=solve(P,N[1],N[2],N[3],step1)
        if sol is None: print('NO',l.strip()); continue
        iv=build(sol); rho=lemma_perm(iv,len(P))
        J=sorted(rho[i]-i for i in range(1,len(rho)))
        assert J==sorted(x), (J,x)
        print('YES',l.strip(),[s[:2] for s in sol])
