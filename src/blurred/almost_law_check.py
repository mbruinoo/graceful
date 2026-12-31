"""Second program for ALMOST_ALL.md, Lemma 1: checks almost_law.json with whole numbers and fractions only.  Shares no code with almost_law.py."""
import json,os
from fractions import Fraction as F
d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'almost_law.json')))
T,R,G,Q=d['T'],d['R'],d['G'],d['Q'];ln,ld=d['lam'];assert (ln,ld)==(1,3)
near={};far={};psi={}
for e in d['sol']:
    if e[0]=='psi': psi[e[1],e[2]]=e[3]
    elif isinstance(e[1],str): far[e[0],int(e[1][1]),e[2]]=e[3]
    else: near[tuple(e[:4])]=e[4]
KI=('I','1','2')
# free cells, from the digit lists of the front
digL=[4,15,30]+list(range(17,28));digH=[7,20]+list(range(8,20))
def used(dig,x,levels=30):                    # is the point x (a fraction) used by the front, levels 0,1,2,... below the top
    for l in range(levels):
        if int(x*3**l) in dig: return True
    return False
def cell(dig,i):                              # 1 free, 0 used, None mixed
    b=[F(i)]+[F(k,3**l) for l in range(8) for k in dig+[q+1 for q in dig] if i<=F(k,3**l)<i+1]
    s={used(dig,x+F(1,10**9)) for x in b}
    return None if len(s)==2 else 0 if True in s else 1
CL=[cell(digL,i) for i in range(T+R+5)];CH=[cell(digH,i) for i in range(T+R+5)]
assert all(c==0 for c in CH[:21]) and all(c==1 for c in CH[21:])
fullL=[i for i,c in enumerate(CL) if c==1 and i>=11]
assert fullL[:7]==[11,12,13,14,16,28,29] and fullL[7]==31 and fullL[7:]==list(range(31,T+R+5)) and all(CL[i]!=1 or i>=11 for i in range(11))
M=11-F(1)-F(7);assert M==3                    # thin set: [0,11) minus cell 4 minus lower levels: 14*(1/3+1/9+...)=7
def J(k,t,i,j):
    if CL[i]!=1 or i<11 or j<21 or abs(i-j)>R or i+j+t<36: return 0
    return far.get((k,t,i-j),0) if i+j>=T else near.get((k,t,i,j),0)
P=lambda k,s:psi.get((k,s),0)
assert all(x>=0 for x in list(near.values())+list(far.values())+list(psi.values()))
print('unit: densities are whole numbers /',Q,' T',T,'R',R,'G',G,' largest density %.3f'%(max(max(near.values()),max(far.values()))/Q))
# (a) places
e=0
for s in range(36,T+4):
    for t in(0,1): e=max(e,abs(2*sum(J(k,t,i,s-t-i) for i in range(11,s-t-20) for k in KI)+2*sum(3*P(k,s) for k in KI)-(Q if s<39 else 2*Q)))
eplace=F(e,2*Q)
# far part exact
for t in(0,1):
    for par in(0,1): assert sum(x for (k,u,z),x in far.items() if u==t and (z-par)%2==0)==Q
    for k in '12': assert 3*sum(x for (q,u,z),x in far.items() if u==t and q==k)==Q
sh=max(abs(sum(z*x for (k,u,z),x in far.items() if u==t)) for t in(0,1))
# moments of the thin set in each cell: bounds from finitely many levels, remainder < 3^-20
mass=[];mom=[]
for i in range(11):
    if i==4: mass.append(F(0));mom.append(F(0));continue
    a,b=F(1),F(1,2)
    for l in range(1,25):
        for k in digL:
            u=F(k,3**l)
            if int(u)==i: a-=F(1,3**l);b-=((u-i)+F(1,2*3**l))*F(1,3**l)
    mass.append(a);mom.append(b)
assert abs(sum(mass)-3)<F(1,3**15)
g=lambda k,j:sum(P(k,i+j)*(mass[i]-mom[i])+P(k,i+j+1)*mom[i] for i in range(11))
fl=lambda k,j:sum(mass[i]*abs(P(k,i+j)-P(k,i+j+1)) for i in range(11))       # bound for the oscillation inside a cell
Dmin,Dmax=9*Q,0;defs=[];osc1=osc2=0
def rec(D,j1,j2,lowparent):
    global Dmin,Dmax
    Dmin=min(Dmin,D);Dmax=max(Dmax,D)
    par,leaf=(j1,j2) if lowparent else (j2,j1)
    return [par-F(D-Q,3), leaf-F(5*Q-2*D,3)]
# (b) thin rows
S={k:sum(x for (q,s),x in psi.items() if q==k) for k in KI};DP=sum(S.values());defs+=rec(DP,S['1'],S['2'],True)
last=(T+R)//2+4
for i in fullL:
    if i<=last:
        for t in(0,1):
            v={k:sum(J(k,t,i,j) for j in range(21,i+R+1)) for k in KI};defs+=rec(sum(v.values()),v['1'],v['2'],True)
for j in range(21,last+1):
    for t in(0,1):
        v={k:sum(J(k,t,i,j) for i in range(11,j+R+1))+g(k,j) for k in KI}
        o=sum(fl(k,j) for k in KI);D=sum(v.values());defs+=rec(D,v['1'],v['2'],False);Dmin=min(Dmin,D-o);Dmax=max(Dmax,D+o)
    osc2=max(osc2,F(o,3)+fl('2',j));osc1=max(osc1,F(2*o,3)+fl('1',j))
mu=min(J(k,t,i,j) for k in KI for i in fullL if i<=last for j in range(max(21,i-G),i+G+1) for t in(0,1) if i+j+t>=36)
mufar=min(far[k,t,z] for k in KI for t in(0,1) for z in range(-G,G+1))
mupsi=min(P(k,s) for k in KI for s in range(50,81))
# rows shared by neighbouring high cells, and columns shared by neighbouring low cells, inside |i-j|<=G and i+j>=39
row=lambda j:{i for i in fullL if abs(i-j)<=G and i+j>=39};col=lambda i:{j for j in range(21,T+R) if abs(i-j)<=G and i+j>=39}
nb=min([len(row(j)&row(j+1)) for j in range(21,last)]+[len(col(a)&col(b)) for a,b in zip(fullL,fullL[1:]) if b<=last]+[len(col(i)) for i in fullL if i<=last])
tot=sum(abs(x) for x in defs)/Q; m0=F(min(mu,mufar,mupsi),Q)
tot+=float(4*T*eplace)                      # correcting the places changes every row a little
rep=4*tot/nb+(osc1+osc2)/Q/nb
print('places: largest error %.1e; splitting: largest error %.1e, sum of all %.1e; centre of the far strip %.1e'%(eplace,max(abs(x) for x in defs)/Q,tot,sh/Q))
print('D between %.4f and %.4f'%(Dmin/Q,Dmax/Q)); assert Dmin>F(108,100)*Q and Dmax<F(242,100)*Q
print('margin of each of the three parts: %.5f (near %.5f, far %.5f, thin %.5f); common cells at least %d'%(m0,mu/Q,mufar/Q,mupsi/Q,nb))
print('repair needed at most %.6f, that is %.2f of the margin'%(rep,rep/m0)); assert rep<F(3,4)*m0
# flux of the far strip, for the record
for k in '12': print('flux carried by part',k,': %.4f'%(sum((-z if k=='1' else z)*x for (q,t,z),x in far.items() if q==k)/2/Q))
print('CHECK PASSED')
