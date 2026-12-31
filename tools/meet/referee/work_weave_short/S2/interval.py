"""S2. Section 4: 'positions vary in intervals of length 3^(k-7) ... the shares change by little'. One branch node of degree d, d-1 leaf clusters on the other side:
the leaf computed from (E) is y = (d-2)(x-q) - (other leaves) + b(b-1)/2.  Share of random choices with y outside [0,w), interval w/3^c."""
import random
R=random.Random(1);k=65;w=3**k;q=w//2
def share(d,c,n=400):
    I=3**(k-c);be=d-1;bad=0;lo=hi=.1
    for _ in range(n):
        x=w//2+w*be//(10*(be-1))+R.randrange(I)-I//2
        y=(d-2)*(x-q)-sum(w//10+R.randrange(I)-I//2 for _ in range(d-2))+be*(be-1)//2
        bad+=not 0<=y<w;s=y/w;lo=min(lo,s);hi=max(hi,s)
    return bad/n,round(lo,3),round(hi,3)
for d in (3,10,50,200,440,1000,3000): print(d,'c=7:',share(d,7),' c=7+ceil(log3 4d):',share(d,7+next(e for e in range(99) if 3**e>=4*d)))
