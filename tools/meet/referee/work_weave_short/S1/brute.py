import itertools,random
from lem10 import *
k=3; w=27
def dg(n,j): return n//3**j%3
def shift(x,e,mk):  # digitwise x_j+e_j
    return sum(((dg(x,j)+e[j])%3)*3**j for j in range(k))
rng=random.Random(1); bad=0
E=[(p,q,1) for p in (1,-1) for q in (1,-1)]
for trial in range(150):
    a=rng.randrange(13,45); b=rng.randrange(15,39); h=rng.randrange(18,36)
    truth=set()
    for x1 in range(w):
        y2=b-x1; y1=a-x1; x2=h-y1
        if not(0<=y2<w and 0<=y1<w and 0<=x2<w): continue
        def side(xa,ya,xb,yb):
            # (xa,c),(d,yb),(u,v) with xa+yb=sum
            out=set()
            for e in E:
              c=shift(xa,e,0)
              for f in E:
                d=shift(yb,[-t for t in f],0)
                u=d+yb-c; v=xa+c-d
                if all(dg(u%w,j)!=dg(v%w,j) for j in (0,1)) and dg(v%w,2)==(dg(u%w,2)+1)%3:
                    out.add((u//w,v//w))
            return out
        s1=side(x1,y1,x2,y2)
        s2=side(x2,y2,x1,y1)
        for p in s1:
            for q in s2: truth.add((y2<0, *p, *q))
    # DP
    m=1<<ZERO
    for j in range(3): m=img(m,(a//3**j%3,b//3**j%3,h//3**j%3),j==2)
    dp=set()
    for i in bits(m):
        b2,b1,bx,cu,cv,cp,cq=ST[i]
        if (b2,b1,bx)==(b//w,a//w,h//w): dp.add((False,cu,cv,cp,cq))
    if dp!=truth: bad+=1
    if trial<3: print(len(dp),len(truth))
print("mismatches",bad)
