import itertools,sys,lem10
from lem10 import *
def build(dirn,vdiff):
    T={}
    for m in (False,True):
        for dg in DIG:
            tab=[0]*len(ST)
            for i,s in enumerate(ST):
                for ns,mk,dirs in gen(s,*dg,m,dirn,vdiff): tab[i]|=1<<ID[ns]
            T[dg,m]=tab
    return T
def gen(s,a,b,h,marked,dirn,vdiff):
    b2,b1,bx,cu,cv,cp,cq=s
    for X in (0,1,2):
        t=b-X-b2; y2,n2=t%3,-(t//3)
        t=a-X-b1; y1,n1=t%3,-(t//3)
        t=h-y1-bx; x2,nx=t%3,-(t//3)
        for e,f,e2,f2 in itertools.product(*[((dirn,) if marked else (1,-1))]*4):
            c=(X+e)%3; d=(y2-f)%3; c2=(x2+e2)%3; d2=(y1-f2)%3
            s1=d+y2-c+cu; s2=X+c-d+cv; s3=d2+y1-c2+cp; s4=x2+c2-d2+cq
            u,v,u2,v2=s1%3,s2%3,s3%3,s4%3
            if marked:
                if v!=(u+vdiff)%3 or v2!=(u2+vdiff)%3: continue
            elif u==v or u2==v2: continue
            yield (n2,n1,nx,s1//3,s2//3,s3//3,s4//3),(X,d,x2,d2),(e,f,e2,f2)
for dirn,vdiff in [(1,1),(1,2),(-1,1),(-1,2)]:
    T=build(dirn,vdiff); lem10.T.update(T); lem10._c.clear()
    seen={(1<<ZERO,0)}; todo=list(seen); behind=set(); empty=0
    while todo:
        m,p=todo.pop()
        for dg in DIG:
            n=img(m,dg,p==2)
            if not n: empty+=1; continue
            if p==2: behind.add(n)
            q=(n,(p+1)%3)
            if q not in seen: seen.add(q); todo.append(q)
    mins=[]
    for m in sorted(behind,key=lambda x:bin(x).count('1')):
        if not any(x&m==x for x in mins): mins.append(m)
    print(dirn,vdiff,"pairs",len(seen),"empty",empty,"minimal",len(mins))
