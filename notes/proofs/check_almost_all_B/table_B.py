"""Reader B: what the repair of section 3.6 needs from the table almost_law.json, in fractions (own reading of the file; writes nothing)."""
import json,os
from fractions import Fraction as F
d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../src/blurred/almost_law.json')));Q=d['Q']
near={};far={};psi={}
for e in d['sol']:
    if e[0]=='psi':psi[e[1],e[2]]=F(e[3],Q)
    elif e[1] in('w0','w1'):far[e[0],int(e[1][1]),e[2]]=F(e[3],Q)
    else:near[tuple(e[:4])]=F(e[4],Q)
KI=('I','1','2');full=[11,12,13,14,16,28,29]+list(range(31,400));fs=set(full);A=[4,15]+list(range(17,28))+[30]
beta=lambda s:0 if s<36 else F(1,2) if s<39 else F(1)
T=lambda k,t,i,j:0 if i not in fs or j<21 or abs(i-j)>50 or i+j+t<36 else far.get((k,t,i-j),0) if i+j>=120 else near.get((k,t,i,j),0)
p=lambda k,s:psi.get((k,s),0)
S={(s,t):sum(T(k,t,i,s-t-i) for i in range(11,s) for k in KI)+3*sum(p(k,s) for k in KI) for s in range(36,150) for t in(0,1)}
ep=max(abs(v-beta(s)) for (s,t),v in S.items());assert all(v==1 for (s,t),v in S.items() if s>=124);print('places: error at most %.2e, none from place 124 on'%ep)
nf={(s,t):beta(s)/v for (s,t),v in S.items()}            # correct the places first (factor by place cell and triangle: r and 1-r parts kept apart)
G=lambda k,t,i,j:T(k,t,i,j)*nf.get((i+j+t,t),1);pp=lambda k,s:p(k,s)*(nf[s,0]+nf[s,1])/2 if s in range(36,150) else 0
ms=[];mo=[]
for i in range(11):
    a,b=(F(1),F(1,2)) if i!=4 else (F(0),F(0))
    if i!=4:
        for l in range(1,30):
            for q in A:
                u=F(q,3**l)
                if int(u)==i:a-=F(1,3**l);b-=(u-i+F(1,2*3**l))/3**l
    ms.append(a);mo.append(b)
g=lambda k,j:sum(pp(k,i+j)*(ms[i]-mo[i])+pp(k,i+j+1)*mo[i] for i in range(11));osc=lambda k,j:sum(ms[i]*abs(pp(k,i+j)-pp(k,i+j+1)) for i in range(11))
def res(v,lowend):  # residuals: part 1, part 2 (wanted minus present), and D
    D=sum(v);P,L=(D-1)/3,1-F(2,3)*(D-1);return (P-v[1],L-v[2],D) if lowend else (L-v[1],P-v[2],D)
r1=[];r2=[];Ds=[];os1=os2=0
v=[sum(pp(k,s) for s in range(36,120)) for k in KI];a,b,D=res(v,True);r1.append(('L',0,3*a));r2.append(('L',0,3*b));th=max(abs(a),abs(b));Ds.append(D);mx=0
for c in range(11,150):
    for end in('L','H'):
        if (end=='L' and c in fs) or (end=='H' and c>=21):
            q=[]
            for t in(0,1):
                v=[sum(G(k,t,*((c,j) if end=='L' else (j,c))) for j in range(11,c+51)) for k in KI]
                if end=='H':v=[x+g(k,c) for x,k in zip(v,KI)]
                q.append(res(v,end=='L'));Ds.append(q[-1][2]);mx=max(mx,abs(q[-1][0]),abs(q[-1][1]))
            r1.append((end,c,(q[0][0]+q[1][0])/2));r2.append((end,c,(q[0][1]+q[1][1])/2))
            if end=='H':o=sum(osc(k,c) for k in KI);os1=max(os1,F(2,3)*o+osc('1',c));os2=max(os2,o/3+osc('2',c))
def flux(r,parent):   # parents minus leaves, summed up to each cell, both ends together
    best=0;run=0
    for c in range(0,150):
        run+=sum(x if e==parent else -x for e,cc,x in r if cc==c);best=max(best,abs(run))
    return best,run,sum(abs(x) for _,_,x in r)
f1=flux(r1,'L');f2=flux(r2,'H');w=35*2*mx
print('residuals: thin %.1e, cell ends %.1e; oscillation %.5f (part 1) %.5f (part 2); D between %.4f and %.4f'%(th,mx,os1,os2,min(Ds),max(Ds)))
print('flux missing, part 1: largest %.2e, far strip %.2e, sum of sizes %.2e; part 2: %.2e, %.2e, %.2e; smear over 35 cells %.1e'%(*map(float,f1),*map(float,f2),w))
mg=min([T(k,t,i,j) for k in KI for t in(0,1) for i in full if i<125 for j in range(max(21,i-35),i+36) if i+j+t>=36]+[p(k,s) for k in KI for s in range(50,81)])
print('margin %.6f; psi at place cells 80, 81: %s'%(mg,[[float(p(k,s)) for k in KI] for s in(80,81)]))
par=lambda i,j:abs(i-j)<=35 and i+j>=39
n1=min(sum(par(i,j) and par(i,j+1) for i in full if i<200) for j in range(21,140));n2=min(sum(par(a,j) and par(b,j) for j in range(21,250)) for a,b in zip(full,full[1:]) if b<140)
print('least number of common partners: neighbouring high cells',n1,' neighbouring free low cells',n2)
tot=[(float(os1+4*mx+2*(max(f1[0],f1[2]))))/19,(float(os2+4*mx+2*f2[2]))/19];print('change per pair x U at most %.6f + %.6f = %.6f = %.2f of the margin'%(*tot,sum(tot),sum(tot)/float(mg)))
print('centre of the far strip, by triangle:',[float(sum(z*x for (k,u,z),x in far.items() if u==t)) for t in(0,1)],' flux carried far out:',[float(sum((-z if k=='1' else z)*x for (q,t,z),x in far.items() if q==k)/2) for k in'12'])
