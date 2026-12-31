# S1: Lemma 10 from the text. state = (borrow y2, borrow y1, borrow x2, carry u, v, u', v')
import itertools
ID={}; ST=[]
for s in itertools.product((0,1),(0,1),(0,1),(-1,0,1),(-1,0,1),(-1,0,1),(-1,0,1)):
    ID[s]=len(ST); ST.append(s)
ZERO=ID[(0,0,0,0,0,0,0)]
def step(s,a,b,h,marked):
    """yield (newstate, (x1,d,x2,d'), (X,e,f,e2,f2))"""
    b2,b1,bx,cu,cv,cp,cq=s
    for X in (0,1,2):
        t=b-X-b2; y2,n2=t%3,-(t//3)
        t=a-X-b1; y1,n1=t%3,-(t//3)
        t=h-y1-bx; x2,nx=t%3,-(t//3)
        for e,f,e2,f2 in itertools.product(*[((1,) if marked else (1,-1))]*4):
            c=(X+e)%3; d=(y2-f)%3; c2=(x2+e2)%3; d2=(y1-f2)%3
            s1=d+y2-c+cu; s2=X+c-d+cv; s3=d2+y1-c2+cp; s4=x2+c2-d2+cq
            u,v,u2,v2=s1%3,s2%3,s3%3,s4%3
            if marked:
                if v!=(u+1)%3 or v2!=(u2+1)%3: continue
            elif u==v or u2==v2: continue
            yield (n2,n1,nx,s1//3,s2//3,s3//3,s4//3),(X,d,x2,d2),(X,e,f,e2,f2)
DIG=list(itertools.product(range(3),repeat=3))  # (a,b,h)
T={}
for m in (False,True):
    for dg in DIG:
        T[dg,m]=[0]*len(ST)
        for i,s in enumerate(ST):
            mask=0
            for ns,_,_ in step(s,*dg,m): mask|=1<<ID[ns]
            T[dg,m][i]=mask
def bits(m):
    while m:
        l=m&-m; yield l.bit_length()-1; m^=l
_c={}
def img(mask,dg,m):
    k=(mask,dg,m)
    r=_c.get(k)
    if r is None:
        tab=T[dg,m]; r=0
        for i in bits(mask): r|=tab[i]
        _c[k]=r
    return r
