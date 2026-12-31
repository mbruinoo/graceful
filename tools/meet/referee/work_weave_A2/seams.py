"""random shapes, stretch lengths put at the seams of the three cases; argument: seed, seconds, k"""
import build8;from t1 import *
sd,lim,k=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);r=random.Random(sd);w=3**k
SH={'sp3':[(0,1),(0,2),(0,3)],'sp4':[(0,i) for i in(1,2,3,4)],'sp5':[(0,i) for i in range(1,6)],'H':[(0,1),(0,2),(0,3),(1,4),(1,5)],'cat3':[(0,1),(1,2),(0,3),(0,4),(1,5),(2,6),(2,7)],'d34':[(0,1),(0,2),(0,3),(1,4),(1,5),(1,6)],'d55':[(0,1)]+[(0,i) for i in(2,3,4,5)]+[(1,i) for i in(6,7,8,9)],'cat4':[(0,1),(1,2),(2,9),(0,3),(0,4),(1,5),(2,6),(9,7),(9,8)]}
SE=[.2,.5,.74,.7499,.7501,.76,1.0,1.24,1.2499,1.2501,1.26,1.5,2.2499,2.2501,1.75]
t=time.time();n=ok=0
while time.time()-t<lim:
    nm=r.choice(['sp3','sp4','H'] if k==3 else list(SH));sh=SH[nm];h=r.randrange(len(sh));R=16000 if k==3 else 40000;build8.EDGE=0 if k==3 else 1000
    small=k==3;L=[2*int(r.choice(SE[:7] if small else SE)*R)+r.choice((0,1)) for _ in sh];L[h]=0;L[h]=w*R-sum(L)+r.randrange(w)
    print(nm,end=' ');n+=1;ok+=bool(go([(u,v,l) for (u,v),l in zip(sh,L)],k,sd*100+n,250 if k==3 else 300))
print('trees',n,'right',ok)
