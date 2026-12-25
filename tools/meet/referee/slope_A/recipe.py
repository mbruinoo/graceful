# Referee A: section 5 of aprime_24dec.md with the sizes of SLOPE.md section 1, read literally. Own program.
# For a demand of kind A, C, Z or E it makes the cut the text names, and asserts every inequality, the kind, size and
# parity of both pieces, by the definitions. usage: recipe.py N1 N2 TRIES SEED
import os, sys, random
from fractions import Fraction as F
CA,CB,M0,HAND=map(int,os.environ.get('SLOPE','26 100 27 85').split())   # other slopes: only for the lead
mu=lambda m: CA*m//CB-3
def sz(w):
    s=[0,0]
    for i,c in enumerate(w): s[i&1]+=1; s[1-(i&1)]+=c
    return s
def allowed(w,p,q):
    L=len(w); s=sz(w); place={0:p,L-1:q}
    for e,nb in((0,1),(L-1,L-2)):
        if w[e]==0 and nb not in(0,L-1):
            if place[e]==0: place[nb]=0
            elif place[e]==s[e&1]-1: place[nb]=s[nb&1]-1
    D=(s[0]-1)*(s[1]-1)
    for i in range(L):
        if (i>0)+(i<L-1)+w[i]==2:
            if i not in place: return True
            D+=place[i]
    return D%2==0
def kinds(w):
    k={'A'}
    if all(w): k.add('C')
    if w[0]==0 and all(w[1:]): k.add('Z')
    if len(w)>3 and w[-1]==1 and w[-2]==0 and all(w[:-2]): k.add('E')
    return k
def covered(w,p,q):   # is the demand one of I(n) for the piece? (allowed is tested apart)
    n=len(w)+sum(w); k=kinds(w); G=sz(w)[(len(w)-1)&1]
    if n<M0 or q>G-1: return False
    return (p in(0,1) and q>=mu(n)) or ('C' in k and p<=2 and q>=mu(n)-1) or ('Z' in k and p<=1 and q>=mu(n)-1) or ('E' in k and p==2 and q>=mu(n))
no3=lambda w: '000' not in ''.join(map(str,w))
stat={}
class Bad(Exception): pass
def need(c,msg):
    if not c: raise Bad(msg)
def theta(w,p):
    n=len(w)+sum(w); k=kinds(w)
    return mu(n)-1 if ('C' in k or ('Z' in k and p<=1)) else mu(n)
def data(w,i):  # cut before step i
    x,y=w[:i],w[i:]; sx,sy=sz(x),sz(y); gs=(len(w)-1)&1; zs=(i-1)&1
    return x,y,sx[zs],sy[0],sx[gs]   # P = z's side in x, Q = u's side in y, G_x
def case1(w,p,q,i,name):
    x,y,P,Q,Gx=data(w,i); c=q-Gx; yb=y[::-1]; nx,ny=len(x)+sum(x),len(y)+sum(y)
    need(nx>=M0 and ny>=M0,name+' size'); need(c in(0,1,2),name+' c')
    ty=theta(yb,c); tx=theta(x,p); need(P-tx-ty>=2,name+' count')
    if c==2: need('E' in kinds(yb),name+' kind E')
    for d in(ty,ty+1):
        need(1<=d<=Q-2 and 1<=P-1-d<=P-2,name+' extreme')
        a,b=allowed(x,p,P-1-d),allowed(yb,c,d)
        if a and b:
            need(covered(x,p,P-1-d) and covered(yb,c,d),name+' covered'); return i,d
    raise Bad(name+' parity')
def tailshape(y):
    n=len(y)+sum(y); return M0+1<=n<=M0+5 or (M0+6<=n<=M0+8 and all(y[4:len(y)-2]))
def case2(w,p,q,i,name):
    x,y,P,Q,Gx=data(w,i); t=q-Gx; nx=len(x)+sum(x)
    need(0<=t<sz(y)[(len(y)-1)&1],name+' depth'); need(tailshape(y),name+' tail shape %s'%y); need(nx>=HAND-M0-8,name+' |x|')
    need(2*P>=nx-1,name+' room'); okpi=[]
    for pi in(1,2):
        a={allowed(x,p,P-1-d) for d in range(pi,7,2)}; b={allowed(y,d,t) for d in range(pi,7,2)}
        need(len(a)==1 and len(b)==1,name+' parity depends on more'); 
        if a=={True} and b=={True}: okpi.append(pi)
    need(okpi,name+' parity')
    for d in range(1,7): need(covered(x,p,P-1-d) and d<=Q-2,name+' covered')
    return i,okpi
def bare0(x): return len(x)>1 and x[-1]==0 and all(x[:-1])       # 1^k 0
def zj(y): return y[0]==0 and all(y[1:])                         # 0 1^j
def j00(y): return len(y)>2 and y[-2:]==[0,0] and all(y[:-2])
def picks(x,p): return all(x) or zj(x) or (x[:2]==[0,0] and all(x[2:]) and p==0)
def follow(w,p,q):
    L=len(w); gs=(L-1)&1; G=sz(w)[gs]; pre=[[0,0]]
    for i,c in enumerate(w): a=pre[-1][:]; a[i&1]+=1; a[1-(i&1)]+=c; pre.append(a)
    i=max(i for i in range(1,L+1) if (i-1)&1==gs and pre[i][gs]<=q)   # last step on G with G_x<=q
    need(i<L,'main cut'); c=q-pre[i][gs]; need(c in(0,1),'c'); need(c==0 or w[i]==1,'star')
    x,y=w[:i],w[i:]; ny=len(y)+sum(y)
    if ny>=M0+2:
        T1=bare0(x) and p==1; T3=j00(y) and c==0 and picks(x,p); need(not(zj(y) and c%2==1),'T2 at main')
        if T1 and c==1: b='1:T1c1'; r=case1(w,p,q,i+1,b)
        elif T1:
            if zj([0]+y): b='1:F'; r=case1(w,p,q,i-2,b)
            else: b='1:T1c0'; r=case1(w,p,q,i-1,b)
        elif T3: b='1:T3'; r=case1(w,p,q,i-1,b)
        else: b='1:main c=%d'%c; r=case1(w,p,q,i,b)
        ch='1'
    else:
        ch='2'; n=pre[L][0]+pre[L][1]; k=max(j for j in range(1,L) if n-sum(pre[j])>=M0+1)
        P=pre[k][(k-1)&1]; a='k'
        if 2*P<sum(pre[k]): k-=1; a='k-1'
        x,y,P,Q,Gx=data(w,k); t=q-Gx
        if bare0(x) and p==1:
            if zj([0]+y): b='2:T1 twice'; r=case2(w,p,q,k-2,b)
            else: b='2:T1'; r=case2(w,p,q,k-1,b)
        elif zj(y) and t%2==1:
            if bare0(w[:k-2]) and p==1: b='2:T2 then T1'; r=case2(w,p,q,k-1,b)
            else: b='2:T2'; r=case2(w,p,q,k-2,b)
        elif j00(y) and t==0 and picks(x,p): b='2:T3'; r=case2(w,p,q,k-2,b)
        else: b='2:'+a; r=case2(w,p,q,k,b)
    stat[b]=stat.get(b,0)+1; return ch,r
def demands(w):
    n=len(w)+sum(w); G=sz(w)[(len(w)-1)&1]; k=kinds(w); m=mu(n)
    for p in(0,1,2):
        lo=min([m]*(p<2)+[m-1]*('C' in k or('Z' in k and p<2))+[m]*('E' in k and p==2)+[999])
        for q in range(lo,G):
            if allowed(w,p,q): yield p,q
def words(n1,n2,tries,rng):
    ends=[[],[0],[0,0],[0,1],[1,0],[0,0,1],[1,0,0],[0,1,0],[0,0,1,0],[0,1,0,0],[0,0,1,0,0],[1,0,1],[1,0,1,0,0]]
    for n in range(n1,n2+1):                      # every word with leafed middle and any two ends of this list, and one inner break
        for a in ends:
            for b in ends:
                r=n-len(a)-sum(a)-len(b)-sum(b)
                if r%2==0: yield a+[1]*(r//2)+b
                for br in([0],[0,0]):
                    r2=r-len(br)
                    if r2%2==0:
                        for j in range(0,r2//2+1): 
                            w=a+[1]*j+br+[1]*(r2//2-j)+b
                            if no3(w): yield w
        for m1 in([0],[0,0],[1],[0,1],[1,0],[1,1],[0,1,1],[1,1,0]):   # two inner breaks: 1^j 0 .. 0 1^k
            r3=n-2-len(m1)-sum(m1)
            if r3%2==0:
                for j in range(1,r3//2):
                    w=[1]*j+[0]+m1+[0]+[1]*(r3//2-j)
                    if no3(w): yield w
    for _ in range(tries):
        n=rng.randint(n1,n2); f=rng.choice([.05,.2,.4,.6,.9,1]); w=[]; r=n; mode=rng.random()
        while r:
            if r==1: c=0
            else: c=1 if rng.random()<f else 0
            if mode<.3 and rng.random()<.1: f=rng.choice([0,.5,1])
            if c==0 and w[-2:]==[0,0]:
                if r==1: break
                c=1
            w.append(c); r-=1+c
        if r==0: yield w
if __name__=='__main__':
    n1,n2,tr,sd=map(int,sys.argv[1:5]); rng=random.Random(sd); cnt=bad=0
    for w in words(n1,n2,tr,rng):
        if not no3(w): continue
        D=list(demands(w))
        if n1>=110 and len(D)>12: D=rng.sample(D,12)
        for p,q in D:
            cnt+=1
            try: follow(w,p,q)
            except Bad as e:
                bad+=1
                if bad<6: print('FAIL',''.join(map(str,w)),p,q,e)
    print('sizes',n1,n2,'demands',cnt,'failures',bad,stat)
