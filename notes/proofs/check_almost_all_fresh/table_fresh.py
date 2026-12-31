"""Fresh reader: T1-T7 of Lemma 1 (almost_all_B_31dec.md, section 2) from almost_law.json, from the statements, whole numbers/fractions."""
import json,os
from fractions import Fraction as Fr
from collections import defaultdict
d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../src/blurred/almost_law.json')))
Q=d['Q'];K='I','1','2'
psi=defaultdict(int);far=defaultdict(int);near=defaultdict(int);n=0
for e in d['sol']:
    v=e[-1];assert isinstance(v,int) and 0<=v<=Q,e;n+=1
    if e[0]=='psi':assert (e[1],e[2]) not in psi;psi[e[1],e[2]]=v
    elif isinstance(e[1],str):
        assert e[1] in('w0','w1') and (e[0],int(e[1][1]),e[2]) not in far;far[e[0],int(e[1][1]),e[2]]=v
    else:assert tuple(e[:4]) not in near;near[tuple(e[:4])]=v
print('entries',n,'near',len(near),'far',len(far),'psi',len(psi))
low=[i for i in range(11,300) if i not in(15,*range(17,28),30)];L=set(low)
# T1
bad=[k for k in near if k[2] not in L or k[3]<21 or abs(k[2]-k[3])>50 or k[2]+k[3]+k[1]<36]
bad2=[k for k in near if k[2]+k[3]>=120];print('T1 bad near',len(bad),' near entries at i+j>=120:',len(bad2),' far |i-j|>50:',[k for k in far if abs(k[2])>50],' psi places',min(k[1] for k in psi),max(k[1] for k,v in psi.items() if v))
def T(k,t,i,j):
    if i not in L or j<21 or abs(i-j)>50:return 0
    return far.get((k,t,i-j),0) if i+j>=120 else near.get((k,t,i,j),0)
P=lambda k,s:psi.get((k,s),0)
# T2
tot={}
for s in range(20,420):
    for t in(0,1):tot[s,t]=sum(T(k,t,i,s-t-i) for k in K for i in range(11,s))+3*sum(P(k,s) for k in K)
want=lambda s:0 if s<36 else Q//2 if s<39 else Q
err={q:abs(v-want(q[0])) for q,v in tot.items()}
print('T2 max error %.3g; last place with error %s'%(max(err.values())/Q,max([q[0] for q,v in err.items() if v],default=None)))
# T6
for t in(0,1):print('T6 tri',t,{k:Fr(sum(v for (a,u,z),v in far.items() if a==k and u==t),Q) for k in K},'parity totals',[Fr(sum(v for (a,u,z),v in far.items() if u==t and z%2==p),Q) for p in(0,1)])
print('T6 sum (i-j)*density, triangles added and halved: %.3g'%(sum(z*v for (a,u,z),v in far.items())/2/Q),' each:',[sum(z*v for (a,u,z),v in far.items() if u==t)/Q for t in(0,1)])
print('f1 = sum (j-i)*part1: %.6f ; f2 = sum (i-j)*part2: %.6f'%(sum(-z*v for (a,u,z),v in far.items() if a=='1')/2/Q,sum(z*v for (a,u,z),v in far.items() if a=='2')/2/Q))
# T4
m=min([T(k,t,i,j) for k in K for t in(0,1) for i in low if i<140 for j in range(max(21,i-35),i+36) if i+j+t>=36]);mp=min(P(k,s) for k in K for s in range(50,81))
print('T4 margin pairs %.6f psi %.6f ; psi 49, 81: %s'%(m/Q,mp/Q,[[P(k,s)/Q for k in K] for s in(49,81)]))
# T5
pt=lambda i,j:abs(i-j)<=35 and i+j>=39
print('T5',min(sum(pt(a,j) and pt(b,j) for j in range(21,400)) for a,b in zip(low,low[1:]) if b<200),min(sum(pt(i,j) and pt(i,j+1) for i in low) for j in range(21,200)))
# thin set, infinitely many levels, as intervals for very deep level: use real integers with U=3^9
U=3**9;used=set([0,*range(6,12)])
for k in range(10):
    q=3**k
    for t in(4,15,*range(17,28),30):
        if t*q<11*U:used.update(range(t*q,min((t+1)*q,11*U)))
thin=[x for x in range(11*U) if x not in used];print('thin size/U',len(thin)/U,' odd-even',sum(1 if x%2 else -1 for x in thin))
# rows by real integers on a grid of y (no use of the page's formula); place totals corrected exactly as F does
def dens(k,x,j):
    z=x+j
    if x<11*U:return P(k,z//U)
    i,a=divmod(x,U);c,b=divmod(j,U);return T(k,int(a+b>=U),i,c)
def norm(z): # sum over pairs of place z, /U/Q ; r+1 and U-1-r
    s,r=divmod(z,U);th=3*sum(P(k,s) for k in K)
    return ((r+1)*(tot[s,0]-th)+(U-1-r)*(tot[s,1]-th))/U+len(thin)/U*sum(P(k,s) for k in K)
import bisect
cnt=[0]*(11)+[0]
def row(end,c,b): # cell c, offset b (0<=b<1): totals per part, piecewise exact with place correction by cell+triangle mean at z
    out=[]
    for k in K:
        s=0.
        for o in (range(21,c+52) if end=='L' else low):
            if end=='H' and o>c+51:break
            i,j=(c,o) if end=='L' else (o,c)
            for t in(0,1):
                v=T(k,t,i,j)
                if v:
                    w=(1-b) if t==0 else b
                    s+=v*w*want(i+j+t)/tot[i+j+t,t]
        out.append(s/Q)
    return out
thincell=[[] for _ in range(11)]
for x in thin:thincell[x//U].append(x%U)
def thinrow(c,B): # high number cU+B
    r=[0,0,0]
    for i in range(11):
        n1=len(thincell[i])-bisect.bisect_left(thincell[i],U-B);n0=len(thincell[i])-n1
        for q,k in enumerate(K):
            for s,nn in((i+c,n0),(i+c+1,n1)):
                if s in range(36,86):r[q]+=P(k,s)*nn/U/Q*want(s)/((tot[s,0]+tot[s,1])/2)
    return r
def resid(v,end):
    D=sum(v);p,l=(D-1)/3,1-2*(D-1)/3
    return (D,p-v[1],l-v[2]) if end=='L' else (D,l-v[1],p-v[2])
Dm=[9,0];t1=t2=0;mx=0;o1=o2=0;run1=run2=0;f=[0,0]
v=[sum(P(k,s)*want(s)/((tot[s,0]+tot[s,1])/2) for s in range(36,86))/Q for k in K];D,a,b=resid(v,'L');print('thin: D %.5f residuals %.2e %.2e'%(D,a,b));t1+=3*abs(a);t2+=3*abs(b)
G=40
for c in range(11,140):
    if c in L:
        q=[resid(row('L',c,b),'L') for b in(0,1)]
        for z in q:Dm=[min(Dm[0],z[0]),max(Dm[1],z[0])];mx=max(mx,abs(z[1]),abs(z[2]))
        t1+=abs(q[0][1]+q[1][1])/2;t2+=abs(q[0][2]+q[1][2])/2
    if c>=21:
        pts=[(g+.5)/G for g in range(G)];R=[resid([x+y for x,y in zip(row('H',c,b),thinrow(c,int(b*U)))],'H') for b in pts]
        m1=sum(r[1] for r in R)/G;m2=sum(r[2] for r in R)/G;t1+=abs(m1);t2+=abs(m2)
        o1=max(o1,max(abs(r[1]-m1) for r in R));o2=max(o2,max(abs(r[2]-m2) for r in R))
        for r in R:Dm=[min(Dm[0],r[0]),max(Dm[1],r[0])]
print('T7 D in',Dm);print('T3 low-cell-end residual max %.2e; cell-sum sizes t1 %.2e t2 %.2e; oscillation seen o1 %.5f o2 %.5f'%(mx,t1,t2,o1,o2))
th=(4*(t1+t2)+o1+o2)/19;print('theta seen %.6f = %.2f mu; with the page bounds %.6f = %.3f mu'%(th,th/.00215,(4*.0018+.0181)/19,(4*.0018+.0181)/19/.00215))
