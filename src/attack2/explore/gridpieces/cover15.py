"""For each k and each class m mod 15, look for a pure-tops family with n3 holes near 2m/3 and
n5 holes near each of 2m/5, 4m/5 (n3 + 2 n5 = k). Verified from the definition for all L <= LMAX in class."""
import sys, itertools, json
from fractions import Fraction as F
from zonesearch import shadows, matchable, verify
def find(k,s,n3,n5,W,d=15,LMAX=1500):
    m=d*60+s; M=m-k
    spec=[(F(2,3),n3),(F(2,5),n5),(F(4,5),n5)]
    pools=[list(itertools.combinations([int(z*m)+o for o in range(-W,W+1)],n)) for z,n in spec]
    for parts in itertools.product(*pools):
        C=sorted(c for part in parts for c in part)
        if len(set(C))<k: continue
        sh=shadows(M,C)
        if len(set(sh))<k: continue
        perm=matchable(m,C,sh)
        if not perm: continue
        fam,good=verify(k,d,s,C,perm,m,Lmax=LMAX)
        cls=[L for L in range(1,LMAX-2*d-2*k) if (L+2*k)%d==s]
        start=min((L for L in cls if all(x in good for x in cls if x>=L)),default=None)
        if start is not None and start<=LMAX-100: return fam,perm,start
    return None
if __name__=="__main__":
    k=int(sys.argv[1]); W=int(sys.argv[2]); out={}
    for s in range(15):
        r=None
        for n5 in range(0,k//2+1):
            n3=k-2*n5
            r=find(k,s,n3,n5,W)
            if r: break
        if r:
            fam,perm,start=r
            out[s]=([(str(a),str(b)) for a,b in fam],list(perm),start,n3,n5)
            print(f"k={k} m=15p+{s}: n3={n3} n5={n5} holes(c=a*p+b)={out[s][0]} tops t={list(perm)} valid for all L>={start} in class",flush=True)
        else: print(f"k={k} m=15p+{s}: none found",flush=True)
    json.dump(out,open(f"cover15_k{k}.json","w"))
