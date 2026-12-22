# tune.py LOG: which beam weights go with success (difference of means in standard deviations, successes against failures inside the same tree)
import sys,math
from collections import defaultdict
N='run debt need lcore noise pf loose l1 l2 l3 l4 l5 l6 slack cnd opn hgt leaf bal hol sum cap'.split();D=defaultdict(list)
for l in open(sys.argv[1]):
    w=l.split()
    if w and w[0]=='T': D[w[1]].append((int(w[4]),[float(x) for x in w[5:]]))
# field 4 = length at which the try died (0 = found).  Correlation with -death, inside each tree; and quartiles of the best tenth
import statistics as S
def cor(a,b):
    ma,mb=S.mean(a),S.mean(b);sa=S.pstdev(a);sb=S.pstdev(b);return sum((x-ma)*(y-mb) for x,y in zip(a,b))/len(a)/(sa*sb) if sa*sb else 0
n=sum(map(len,D.values()))
for j,nm in enumerate(N):
    c=sum(len(R)*cor([r[j] for _,r in R],[-d for d,_ in R]) for R in D.values())/n
    b=sorted(r[j] for R in D.values() for d,r in sorted(R,key=lambda q:q[0])[:max(1,len(R)//10)])
    print(f'{nm:6} cor {c:+.2f} (se {n**-.5:.2f}) best tenth {b[len(b)//4]:.2f} {b[len(b)//2]:.2f} {b[3*len(b)//4]:.2f}')
print('found',sum(d==0 for R in D.values() for d,_ in R),'of',n,'median death',S.median(d for R in D.values() for d,_ in R))
