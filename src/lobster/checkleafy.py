# checkleafy.py N seed : random leafy lobsters, unequal numbers of arms, very uneven leaf numbers. check() from checkpair.py knows nothing about rings.
import sys,random
from collections import Counter
from checkpair import check
from leafy import build
import walk
def rnd(t,R):
    M=R.choice([1,2,3,4,6]);mm=R.choice([1,2,3]);sp=[];n=0;wild=R.choice([0,1,2])
    arms=lambda lo=1:tuple(sorted(R.randint(1,M) for _ in range(R.randint(lo,mm))))
    ex=lambda:[R.randrange(3),R.choice([0,0,0,R.randrange(1+t//5)]),R.randrange(1+t//15)][wild]
    while n<t:
        k=R.choice([0,2,2,3,3])
        if k==0:sp.append((ex(),()))
        else:
            A=[arms()]+([arms(0)] if k==3 else [])+[arms()]
            b=walk.table(A[0],A[1],A[2] if k==3 else ());
            if b is None:print('no walk found for',A);continue
            sp+=[(x+ex(),a) for x,a in zip(b[5],A)]
        n=sum(1+K+sum(1+a for a in A) for K,A in sp)
    if R.random()<.4:A=arms();sp.append((max(0,5*len(A)-4)+ex(),A))
    return sp[::-1] if R.random()<.5 else sp
if __name__=='__main__':
    N=int(sys.argv[1]);R=random.Random(int(sys.argv[2]));c=Counter();mx=Counter();big=0
    for t in map(int,(sys.argv[3] if len(sys.argv)>3 else "50,200,1000").split(",")):
        for _ in range(N):
            sp=rnd(t,R);E=build(sp)
            if E is None:c[t,'no plan']+=1;continue
            n=check(sp,E);c[t,'graceful, right tree']+=1;mx[t]=max(mx[t],n);big=max(big,max(k for k,_ in sp))
    print(dict(c),'largest',dict(mx),'most leaves on one node',big)
    sp=rnd(50,R);E=build(sp);i=next(i for i,(k,a) in enumerate(sp) if a);sp2=sp[:];sp2[i]=(sp[i][0]+1,sp[i][1][:-1]+(sp[i][1][-1]-1,)) if sp[i][1][-1]>1 else (sp[i][0]+2,sp[i][1][:-1])
    try:check(sp2,E);print('CONTROL NOT CAUGHT')
    except AssertionError as e:print('control (one leaf moved to another node) caught:',e)
