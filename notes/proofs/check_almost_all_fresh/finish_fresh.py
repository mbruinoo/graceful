"""Fresh reader: (a) sections 4.1/6 tables S2', S3', S4' re-read as ranges and tested with the real front; (b) counts and parity on a small tree.
usage: finish_fresh.py K N seed"""
import sys,random
from collections import Counter
K,N,seed=map(int,sys.argv[1:]);R=random.Random(seed);U=3**(K-1)
used=set([0,*range(6,12)])|{N-i for i in range(6)};stars=[];pairs=[];fl={N}|{N-i for i in range(1,6)}|{N-i for i in range(6,12)}
for k in range(K):
    q=3**k
    for r in range(q):
        S=[(4*q+r,[N-t*q-r for t in range(8,20)]),(N-7*q-r,[t*q+r for t in [*range(17,28),30]])];p=(15*q+r,N-20*q-r);stars+=S;pairs.append(p)
        for c,l in S:
            for x in[c]+l:assert x not in used;used.add(x)
            for x in l:assert abs(x-c) not in fl;fl.add(abs(x-c))
        for x in p:assert x not in used;used.add(x)
        assert p[1]-p[0] not in fl;fl.add(p[1]-p[0])
free=lambda x:0<=x<=N and x not in used
FL=set(range(1,N+1))-fl;assert len(used)==42*U-1 and 2*len(fl)==75*U-1
assert FL=={N-z for z in range(36*U,N) if not(z<39*U and (z-36*U)%2)}
def ok(x,y): # (L4): is J(x->y)>0 guaranteed
    if x==y or not free(x) or not free(y):return False
    if 2*abs(x-y)<=N:return True
    a,b=min(x,y),N-max(x,y);
    if a>=11*U:return b>=21*U and abs(a//U-b//U)<=35 and N-a-b in FL
    return b>=21*U and 50*U<=a+b<81*U
def I(l): # low interval for long length
    z=N-l
    return range(11*U,15*U) if z<56*U else range(31*U,35*U) if z<62*U else range((z+1)//2,(z+1)//2+4*U)
nm=lambda x:(3*N/8,N/2) if 2*x<=N else (N/2,5*N/8)
M0=(3*N/8,7*N/16)
def odd(iv,par=1):
    if isinstance(iv,range):c=[x for x in iv if x%2==par];return R.choice(c)
    while 1:
        x=R.randint(int(iv[0])+1,int(iv[1]))
        if x%2==par:return x
long_=lambda l:2*l>N
def row(tu,u,tv,v): # returns edges [(slot,number)] with expected, elements; tu,tv in s,n,l   (n with something: swap)
    if tu==tv=='n':return swap(row('s',u,'s',v))
    if tu=='n' and tv=='s':return row(tv,v,tu,u)
    if tu=='l' and tv in'sn':return row(tv,v,tu,u)
    if tu=='n' and tv=='l':return swap(row('s',u,'l',v))
    if tu==tv=='s':
        p=odd(nm(u));q=odd((N/16,N/8));return [(p+q,p),(u,p),(v,v+q if 2*v<=N else v-q)],[('s',p+q),('l',abs(u-p)),('n',v+q if 2*v<=N else v-q)],[('n',p),('l',q)]
    if tv=='n':
        p=odd(nm(u));q=odd(nm(v));return [(q,p),(u,p),(q,v)],[('l',abs(p-q)),('l',abs(u-p)),('l',abs(v-q))],[('n',p),('s',q)]
    if tu=='s' and not long_(v):
        p=odd(nm(u));q=odd(M0);return [(q,p),(u,p),(q,q+v)],[('l',abs(p-q)),('l',abs(u-p)),('n',q+v)],[('n',p),('s',q)]
    if tu=='s':
        lo=2*u<=N;iv=I(v);x=odd(iv,1 if lo else 0);p,o=(x,x+v) if lo else (x+v,x);q=odd(nm(u));return [(p,q),(p,o),(u,q)],[('l',abs(p-q)),('n',o),('l',abs(u-q))],[('s',p),('n',q)]
    if long_(v) and not long_(u):u,v=v,u
    p=odd(I(u)) if long_(u) else odd(M0);q=odd(I(v)) if long_(v) else odd(M0)
    return [(p,q),(p,p+u),(q+v,q)],[('l',abs(p-q)),('n',p+u),('s',q+v)],[('s',p),('n',q)]
sw={'s':'n','n':'s','l':'l'}
def swap(r):E,f,o=r;return [(b,a) for a,b in E],[(sw[t],x) for t,x in f],[(sw[t],x) for t,x in o]
fr=[x for x in range(N+1) if free(x)];lens=sorted(FL)
edge=[x for x in fr if x%2][:12]+[x for x in fr if x%2][-12:];le=[l for l in lens if l%2][:10]+[l for l in lens if l%2][-25:]
def pick(t):
    if t=='l':return R.choice(le) if R.random()<.5 else R.choice([l for l in lens[R.randrange(len(lens)-3):][:3] if l%2] or le)
    return R.choice(edge) if R.random()<.5 else R.choice([x for x in fr[R.randrange(len(fr)-3):][:3] if x%2] or edge)
tot=co=0;worst={}
for rep in range(1500):
    for tu in'snl':
        for tv in'snl':
            u,v=pick(tu),pick(tv);
            if tu==tv and u==v:continue
            c=0
            for _ in range(12):
                E,ev,od=row(tu,u,tv,v);el=ev+od;tot+=1
                sl={x for t,x in el if t=='s'};nu={x for t,x in el if t=='n'};z=[x for t,x in ev if t=='l']
                if len(set(el))<5 or sl&nu or 0 in z:c+=1;continue
                assert all(x%2==0 for t,x in ev) and all(x%2 for t,x in od),(tu,u,tv,v,el)
                for t,x in el:assert (x in FL and 2*x<=N) if t=='l' else free(x),(tu,u,tv,v,t,x,el)
                for i,(a,b) in enumerate(E):assert ok(a,b),(tu,u,tv,v,i,a,b)
                L=[abs(a-b) for a,b in E];elu=set(el)|{(tu,u),(tv,v)};use=Counter([('s',a) for a,b in E]+[('n',b) for a,b in E]+[('l',x) for x in L]);
                assert set(use)==elu,(tu,u,tv,v,E,elu)
            co+=c;worst[tu+tv]=max(worst.get(tu+tv,0),c)
print('S3 rows',tot,'draws; coincidences',co,'most in 12 draws',worst)
# S2'
for v in range(0,N+1):
    if free(v):
        g=0
        for _ in range(60):
            y=R.randint(max(0,v-N//2),min(N,v+N//2))
            if (y-v)%2:continue
            if y!=v and free(y):assert ok(v,y) and ok(y,v) and abs(y-v) in FL;g+=1
        assert g>5,v
for l in lens:
    if long_(l):
        for x in I(l):assert ok(x,x+l) and ok(x+l,x),(l,x)
# S4'
n4=0
for rep in range(60000):
    kind=R.choice('lsn');mid=lambda:R.randint(3*N//8+1,5*N//8)
    if kind=='l':z=R.choice([l for l in lens[:5]]+[N//2,N//2-1,R.randint(1,N//2)]);a,y=mid(),mid()
    else:
        e=R.choice(edge+[R.choice(fr)]);z=R.randint(1,N//8);a,y=(e,mid()) if kind=='s' else (mid(),e)
    if (a+y+z)%2:continue
    a1=(a+y-z)//2;y2=(a+y+z)//2;g=(z-y+a)//2
    if a1==a or a1==y or a==y:continue
    t=R.randint(N//32+1,N//16);t=-t if kind=='n' and 2*y<N else t
    y1=a1-t;a2=y-t
    if g+t==0 or abs(t)==abs(g+t):continue
    n4+=1
    for x in(a1,y2,y1,a2):assert free(x),(kind,a,y,z,t)
    for p,q,l in((a1,y1,abs(t)),(a2,y2,abs(g+t)),(a,y1,abs(g+t)),(a2,y,abs(t)),(a1,y2,z)):assert abs(p-q)==l and 2*l<=N and l in FL and ok(p,q),(kind,a,y,z,t,p,q)
    assert a2!=y1
print('S2, S4 fine;',n4,'switches')
# (b) a small tree, counted from front to finish (hooks' places filled at random, not by the law)
hs,hp=3**K-1,(3**K-1)//2;f=N+1-len(used);mL=-(-f//3);m=f-mL;ex=6;inner=m-15*ex
F=set(x for x in range(N+1) if free(x));D=set(FL);assert len(D)==hs+hp+m+mL
for attempt in range(50):
    F2,D2=set(F),set(D);pos=[];deg=Counter();par=[]
    good=True
    for i in range(inner):
        for _ in range(4000):
            g=R.choice(pos) if i>20 else R.choice([0,N]);y=R.choice(tuple(F2)) if i%50==0 else R.randint(0,N)
            if y in F2 and abs(y-g) in D2:break
        else:good=False;break
        F2.discard(y);D2.discard(abs(y-g));pos.append(y);deg[y]+=1;deg[g]+=1
    if good:break
assert good
def edge_to(e): # hang a hook at number e on an inner node by a free length
    for _ in range(20000):
        g=R.choice(pos)
        if abs(g-e) in D2 and g!=e:D2.discard(abs(g-e));deg[g]+=1;return
    raise SystemExit('no neighbour')
H=[c for c,_ in stars]+[R.choice(p) for p in pairs];R.shuffle(H)
for e in H:edge_to(e)
A=[R.choice(pos) for _ in range(mL)]
for i in range(2*ex):
    want=None
    if i==2*ex-1:want=0 # last pair decides the parity
    c=[]
    g0=R.choice(pos) # the neighbour is given by the tree
    for y in R.sample(sorted(F2),len(F2)):
        for g in [g0]:
            if abs(g-y) in D2:c.append((y,g));break
        if len(c)>60:break
    s=12 if i<ex else 1
    if want is None:y,g=c[0];
    else:
        fits=[(y,g) for y,g in c if (sum(A)+y+sum(F2)-y+sum(D2)-abs(y-g))%2==0];pr=Counter(y%2 for y,g in fits);print('last pair: parities that work',dict(pr));y,g=fits[0]
    F2.discard(y);D2.discard(abs(y-g));A+=[y]*s
print('f',f,'m',m,'mL',mL,'inner',inner,'| |A|,|Y|,|D| =',len(A),len(F2),len(D2),' sum parity',(sum(A)+sum(F2)+sum(D2))%2)
