# section 2 (ii): every line of G_b (b odd) with slot(c) <= b+1, enumerated from the bookkeeping alone (all c, l, w, chains, symmetric sets P), against the ten families of gb.py
import itertools,sys
from gb import fams
def lines(b):
    N=2*b+3;S=set()
    for c in range(1,b+2):
        for l in range(1,N+1):
            for w in range(1,N+1):
                a,z=abs(w-c),abs(w-l)
                if l==c or w in(l,c) or a==z: continue
                for kc,q in((a,z),(z,a)):
                    if kc%c: continue
                    ch=[i*c for i in range(2,kc//c+1)];path=[];y=q
                    while y!=l and y not in path and y!=c and y: path.append(y);y=abs(c-y)
                    if y!=l: continue
                    X=ch+path;used=set(X)|{l,c,w}
                    if len(used)!=len(X)+3 or max(used)>N: continue
                    need=b-len(X);prs=[(i,c-i) for i in range(1,(c+1)//2) if i not in used and c-i not in used];mid=[c//2] if c%2==0 and c//2 not in used else []
                    for m in range(len(mid)+1):
                        if need-m>=0 and (need-m)%2==0:
                            for t in itertools.combinations(prs,(need-m)//2): S.add((c,w,l,tuple(sorted(X+mid[:m]+[x for p in t for x in p]))))
    return S
for b in range(5,int(sys.argv[1])+1,2):
    A=lines(b);F={(c,w,l,tuple(sorted(B))) for _,c,w,l,B in fams(b)};assert A==F and len(A)==2*b+8;print(b,len(A),"lines, same as the ten families")
