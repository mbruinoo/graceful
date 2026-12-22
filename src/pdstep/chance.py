# chance.py M KINDS: for each pair (T, v) on m nodes (v of degree 3 or more, not a star) c(T) = sum over the trees T'' one move below it of the share of T'''s PD lines that lead to a PD line of T.
# c is the mean number of ways a system with one random PD line per tree reaches T; e^-c is about the share a random system misses
import sys,math
from collections import defaultdict
M=int(sys.argv[1]);K=sys.argv[2]
tl={};cnt={}
for m in range(4,M+1): tl[m]=[int(l.split(' ',1)[0]) for l in open(f'out/g{m}.txt')]; cnt[m]=defaultdict(int); [cnt[m].__setitem__(t,cnt[m][t]+1) for t in tl[m]]
for m in range(7,M+1):
    t=[l.split() for l in open(f'out/t{m}.txt')];hit=defaultdict(set)
    for l in open(f'out/g{m}.txt'):
        w=l.split();i=int(w[0])
        for e in w[2:]:
            a,b,k=e.split(':')
            if k in K: hit[i].add((int(a),int(b)))
    C=[];low=[]
    for i,(s,D,_) in enumerate(t):
        if int(D) in (2,m-1): continue
        c=sum(1/cnt[a][tl[a][b]] for a,b in hit[i]);C.append(c)
        if c<1.5: low.append((c,s,cnt[m][i]))
    C.sort();low.sort();n=len(C)
    print(f'm {m} pairs {n} mean {sum(C)/n:.2f} least {C[0]:.2f} 10% {C[n//10]:.2f} median {C[n//2]:.2f}  mean e^-c {sum(math.exp(-c) for c in C)/n:.4f}  lowest',' '.join(f'{s}:{c:.2f}:{k}' for c,s,k in low[:3]))
