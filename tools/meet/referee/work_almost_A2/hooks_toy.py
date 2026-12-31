"""Referee A2: the bookkeeping of sec.3 on a homogeneous toy (edge 'length' = x+y mod N, so the ideal law is uniform and (L1),(L2) hold).
Hook places E run down to beta, numbers and lengths do not. Pieces of about N^0.4 nodes, drawn with fixed iota, redrawn on a collision."""
import random, sys, math, numpy as np
N=int(sys.argv[1]);beta=float(sys.argv[2]);late=sys.argv[3]=='late';random.seed(5);np.random.seed(5)
h=int(.06*N);E=np.random.choice(N,h,replace=False);isE=np.zeros(N,bool);isE[E]=True;X=np.flatnonzero(~isE).tolist();E=E.tolist()
mL=math.ceil(len(X)/3);m=len(X)-mL;L=int(N**.4);H=int((1-beta)*h)
numfree=bytearray(b'\1')*N;lenfree=bytearray(b'\1')*N
# inner nodes in m//L pieces (random recursive trees), hooks and waiting leaves at random inner nodes ('late': hooks only at the last half)
hk=[0]*m;wl=[0]*m
for _ in range(H):hk[random.randrange(m//2 if late else 0,m)]+=1
for _ in range(mL):wl[random.randrange(m)]+=1
pos=[0]*m;red=0;i=0;S=[random.choice(X) for _ in range(5)]
opened=E[:]
while i<m:
    k=min(L,m-i);g=random.choice(S)
    while True:
        un=set();ul=set();ue=set();bad=False
        for j in range(k):
            p=g if j==0 else pos[i+int(j*random.random())]
            while True:
                y=random.choice(X);l=(p+y)%N
                if numfree[y] and lenfree[l] and y!=p:break
            if y in un or l in ul:bad=True;break
            un.add(y);ul.add(l);pos[i+j]=y
            for _ in range(hk[i+j]):
                while True:
                    e=random.choice(opened);l=(e+y)%N
                    if lenfree[l]:break
                if e in ue or l in ul:bad=True;break
                ue.add(e);ul.add(l)
            if bad:break
        if not bad:break
        red+=1
    for y in un:numfree[y]=0
    for l in ul:lenfree[l]=0
    if ue:opened=[e for e in opened if e not in ue]
    i+=k
Y=np.frombuffer(numfree,np.uint8).astype(float).copy();Y[isE]=0;D=np.frombuffer(lenfree,np.uint8).astype(float)
V=np.zeros(N);occ=np.zeros(N)
for x,w in zip(pos,wl):V[x]+=w;occ[x]=1
f=np.fft.rfft;inv=lambda z:np.fft.irfft(z,N)
def corr(a,b):return inv(np.conj(f(a))*f(b))     # sum_x a(x) b(x+t)
def rep(name,a,b,idx):
    c=corr(a,b)[idx] if name!='length' else inv(f(a)*f(b))[idx]
    q=c/c.mean();print('  %-22s mean/ideal %.4f  max dev %.3f  sd %.4f  poisson sd %.4f'%(name,c.mean()/(a.sum()*b.sum()/N),abs(q-1).max(),q.std(),(a*a).sum()/a.sum()/c.mean()**.5 if 0 else ((a*a).sum()/a.sum()/c.mean())**.5))
print('N',N,'beta',beta,'late' if late else 'mixed','| L',L,'redrawn pieces',red,'of',m//L,'| open hook places',len(opened),'|Y|',int(Y.sum()),'|D|',int(D.sum()),'slots',int(V.sum()))
rep('slot',Y,D,np.flatnonzero(V));rep('number',V,D,np.flatnonzero(Y));rep('length',V,Y,np.flatnonzero(D))
rep('open hook place',occ,D,np.array(opened));print('  expected |D|-|Y| = open places:',int(D.sum()-Y.sum()),len(opened))
