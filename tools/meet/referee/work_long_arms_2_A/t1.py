# Theorem 1 as written: arms of very unlike lengths, letters heavy on one colour.  Theorem 2: every far place 0..K.
exec(open('build.py').read())
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1
random.seed(seed)
import collections
C=collections.Counter()
for sizes in [(60,60,5000),(60,5000,60),(5000,60,60),(70,70,70),(64,2000,200),(200,64,3000)]:
    for sty in [('any','any','any'),('far','far','near'),('near','near','far'),('far','near','any'),('near','far','any')]:
        ws=[]
        for n,s in zip(sizes,sty):
            m=n
            while True:
                try:ws.append(arm_page(max(m,75),s));break
                except RuntimeError:m+=20
        G,X,Y=ws
        col,pl,E,ig,iu,o=meet(stretchG(G),X,Y,'page')
        verify(col,pl,E);assert len(col)==1+nn(G)+nn(X)+nn(Y);C[o]+=1
print('Theorem 1 (page rule), unlike lengths: right',sum(C.values()),dict(C))
# Theorem 2: far end of R on every place 0..K
tot=0
for trial in range(6):
    while True:
        X=arm_page(random.randint(80,200),random.choice(['any','far','near']))
        Y=word(random.randint(40,300),random.choice(['any','far','near']))
        if mixed(Y) and nn(Y)>=32 and size(X,1)<=size(Y,0)+3:break
    while True:
        R=word(random.choice([32,33,40,90]),random.choice(['any','far','near']))
        if mixed(R) and nn(R)>=32:break
    rcol,rE,rsp=shape(R);x=rcol[rsp[-1]];N=rcol.count(x);K=N-6
    for q in range(K+1):
        def G(d,R=R,q=q):
            assert d==4
            pl=ask(R,rcol.count(0)-1-d,q)
            assert pl is not None
            return flipc([rcol,pl,rE,0])
        col,pl,E,ig,iu,o=meet(G,X,Y,'page');assert o=='II'
        verify(col,pl,E)
        far=ig+rsp[-1];assert pl[far]==q,(q,pl[far])
        tot+=1
print('Theorem 2, every far place 0..K:',tot,'trees right')
