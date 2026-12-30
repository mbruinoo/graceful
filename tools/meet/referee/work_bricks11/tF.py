# referee A: 43.9 rule F with a lobster long arm X and deep G, Y
import random,time,sys
from common import *
from t438 import word,smallblock,compose,inv,allsol
from t439 import star,ro,atdepth,atplace,table
def mixed_ok(w): return True
def longX():
    while True:
        s='';
        while len(s)<12 or len(s)%2 or sum(SIZE[c] for c in s)<25: s+=random.choice('123' if len(s)<2 else '0123')
        r=word('lob',32+random.choice([0,6]))
        if '000' not in s+r: return s,r
res={};fail=0;t0=time.time()
for seed in range(1000):
    if time.time()-t0>150: break
    random.seed(seed); s,r=longX()
    wy=word('deep',random.choice([22,30,45,70,100])); wg=word('deep',random.choice([22,27]))
    T,col,u,(X,Y,G)=star([s+r,wy,wg]); rX,oX=ro(col,u,X);rY,oY=ro(col,u,Y)
    try:
        if oX<=rY+3:
            Xs,X1=X[:len(s)],X[len(s):]
            U=[u]+nodes(Xs); x=Xs[-1][0]; ku=sum(1 for v in U if col[v]==col[u]); kx=sum(1 for v in U if col[v]==col[x])
            Ul=None
            for _ in range(3):
                Ul=search(T,col,U,{u:4,x:kx-1-1})
                if Ul: break
            if not Ul: raise PieceFail('U')
            L=compose(col,[atdepth(T,col,G,4),Ul,atplace(T,col,X1,1),atplace(T,col,Y,oX-4)]);c='II'
        else:
            tb=table(T,col,u,X[:1],s[0],None) if False else None
            opts=allsol(s[0])[0]
            d,dl=random.choice([(d,dl) for d,dl in opts if d<=1 and dl==0])
            S=[u]+nodes(X[:1]); x=X[0][0]; cnt=lambda c:sum(1 for v in S if col[v]==c)
            Ul=search(T,col,S,{u:d,x:cnt(col[x])-1-dl}); assert Ul
            p=cnt(col[u])-1-d
            Gl=atdepth(T,col,G,d);Yl=inv(col,atdepth(T,col,Y,p))
            Al=stretch_ask(T,col,X[1:],('p',rY),('t',1))
            L=compose(col,[Gl,Ul,Yl,Al]);c='I'
        pl=[L[v] for v in range(len(T.adj))]
        ok=check_alpha(T,col,pl); res.setdefault(c,[0,0])[0 if ok else 1]+=1
    except PieceFail as ex: fail+=1
print('F [right,wrong]',res,'piecefail',fail)
