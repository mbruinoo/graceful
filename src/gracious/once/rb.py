# summarise failures of mode B: keep those that are not (ratio -1) and not a star centre
import sys
n=int(sys.argv[1]); other=0; minus=0
for l in open(sys.argv[2]):
    t,rest=l[2:].split('] p='); p,r=map(int,rest.split(' r='))
    par=[int(x) for x in t.split()]; deg=sum(q==p for q in par)+(p>0)
    if r==n: minus+=1
    elif deg!=n-1: other+=1; print('OTHER',l.strip())
print('n',n,'failures: ratio -1:',minus,' other than ratio -1 or star centre:',other)
