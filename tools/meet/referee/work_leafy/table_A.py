# Referee A: own check of leafy_law_1_5.json from the statement of Lemma 1 (no code from the writer read).
# python3 -I table_A.py <path to json>
import json, sys
d=json.load(open(sys.argv[1])); Q=d['Q']; PARTS=('I','1','2')
near={}; far={}; psi={}
for r in d['sol']:
    if r[0]=='psi': assert (r[1],r[2]) not in psi; psi[r[1],r[2]]=r[3]/Q; v=r[3]
    elif len(r)==4: key=(r[0],int(r[1][1]),r[2]); assert key not in far; far[key]=r[3]/Q; v=r[3]
    else: key=(r[0],r[1],r[2],r[3]); assert key not in near; near[key]=r[4]/Q; v=r[4]
    assert isinstance(v,int) and 0<=v<=Q
free=lambda i: i in (11,12,13,14,16,28,29) or i>=31
for (p,t,i,j) in near:
    assert free(i) and j>=21 and abs(i-j)<=60 and i+j+t>=36 and i+j<160,(p,t,i,j)
assert all(abs(k[2])<=60 for k in far)
def T(p,t,i,j):
    if not(free(i) and j>=21) or abs(i-j)>60: return 0.0
    if i+j>=160: return far.get((p,t,i-j),0.0)
    return near.get((p,t,i,j),0.0)
ps=lambda p,s: psi.get((p,s),0.0)
# cells near the cut: is the far law consistent with near entries
# ---- thin set
K=7; U=3**(K-1)
used={0}|set(range(6,12))
A=[4,15]+list(range(17,28))+[30]
q=1
while q<=U:
    for t in A: used.update(range(t*q,(t+1)*q))
    q*=3
thin=[x for x in range(11*U) if x not in used]
print('thin measure/U',len(thin)/U, 'free low cells check', [i for i in range(11,40) if all((i*U+r) not in used for r in range(U))][:12])
tc={c:[x-c*U for x in thin if x//U==c] for c in range(11)}
meas={c:len(v)/U for c,v in tc.items()}
mom={c:sum((r+0.5)/U for r in v)/U for c,v in tc.items()}   # integral of a' over thin in cell c
# ---- places
def want(s): return 0 if s<36 else 0.5 if s<39 else 1.0
worst=0; corr=0; exact_from=None; errs=[]
for s in range(30,420):
    A0=sum(T(p,0,i,s-i) for p in PARTS for i in range(0,s+1))+3*sum(ps(p,s) for p in PARTS)
    A1=sum(T(p,1,i,s-1-i) for p in PARTS for i in range(0,s))+3*sum(ps(p,s) for p in PARTS)
    e=max(abs(A0-want(s)),abs(A1-want(s)))
    errs.append((e,s)); corr+=(abs(A0-want(s))+abs(A1-want(s)))/2
    worst=max(worst,e)
print('places: worst error',max(errs),'sum of corrections (units)',corr,'last nonexact(>1e-9)',max([s for e,s in errs if e>1e-9],default=None))
# ---- numbers
r=0.25
CMAX=330
def table_tot(p,end,x,a):
    if end=='lo': return sum((1-a)*T(p,0,x,j)+a*T(p,1,x,j) for j in range(x-60,x+61))
    return sum((1-a)*T(p,0,i,x)+a*T(p,1,i,x) for i in range(x-60,x+61))
def thin_avg(p,j): return sum(meas[c]*ps(p,c+j)+mom[c]*(ps(p,c+j+1)-ps(p,c+j)) for c in range(11))
def vals(P,L,I,s=None):
    if s is None: s=max(0.0,1-L-I/2)
    D=P+L+I; c=(D-1-11*s)/(1+r)
    return s,c,r*c+12*s-P,1-c-s-L,D
res={}; S={'lo':0,'hi':0}; flux={'lo':[0,0],'hi':[0,0]}
mx=dict(rp=0,rl=0); mn_c=9; mn_ls=9; mx_cs=0; Dmin=9; Dmax=0; lastS={'lo':0,'hi':0}
tot=0; o1=0; o2=0; osc_s_bad=[]
for end,first in (('lo',11),('hi',21)):
    for x in range(first,CMAX):
        if end=='lo' and not free(x): continue
        two=[]
        for a in (0,1):
            v={p:table_tot(p,end,x,a) for p in PARTS}
            if end=='hi':
                for p in PARTS: v[p]+=thin_avg(p,x)
            P=v['1'] if end=='lo' else v['2']; L=v['2'] if end=='lo' else v['1']
            s,c,a_,b_,D=vals(P,L,v['I']); two.append((s,c,a_,b_,D,v))
            mx['rp']=max(mx['rp'],abs(a_)); mx['rl']=max(mx['rl'],abs(b_))
            mn_c=min(mn_c,c); mn_ls=min(mn_ls,1-c-s); mx_cs=max(mx_cs,c+s); Dmin=min(Dmin,D); Dmax=max(Dmax,D)
            if s>1e-5: lastS[end]=max(lastS[end],x)
        S[end]+=(two[0][0]+two[1][0])/2
        # cell averages of residuals (linear in a)
        tot+=abs(two[0][2]+two[1][2])/2+abs(two[0][3]+two[1][3])/2
        if end=='hi' and x<200:
            sl=lambda a:(1-a)*two[0][0]+a*two[1][0]
            av={p:thin_avg(p,x) for p in PARTS}
            for k in range(0,U+1,3):
                b=min(k,U-1)/U; kk=min(k,U-1)
                th={p:0.0 for p in PARTS}
                cnt={}
                for xx in thin: 
                    z=(xx+kk)//U; cnt[z]=cnt.get(z,0)+1
                for p in PARTS: th[p]=sum(n*ps(p,z+x) for z,n in cnt.items())/U
                v={p:table_tot(p,end,x,b)+th[p] for p in PARTS}
                s,c,a_,b_,D=vals(v['2'],v['1'],v['I'],sl(b))
                a0=(1-b)*two[0][2]+b*two[1][2]; b0=(1-b)*two[0][3]+b*two[1][3]
                o1=max(o1,abs(b_-b0)); o2=max(o2,abs(a_-a0))
                mn_c=min(mn_c,c); mn_ls=min(mn_ls,1-c-s); mx_cs=max(mx_cs,c+s); Dmin=min(Dmin,D); Dmax=max(Dmax,D)
# thin numbers
v={p:sum(ps(p,s) for s in range(0,200)) for p in PARTS}
s_t,c_t,a_t,b_t,D=vals(v['1'],v['2'],v['I'])
S['lo']+=3*s_t
print('thin numbers: s',s_t,'c',c_t,'residuals',a_t,b_t,'D',D,'lowest psi place',min(k[1] for k in psi if psi[k]>0))
tot+=3*(abs(a_t)+abs(b_t))
print('max residual at numbers',mx,'; sum of |cell averages| (incl. thin)',tot,'; plus places',tot+corr)
print('wobble o1',o1,'o2',o2)
print('min c',mn_c,'min leaf share',mn_ls,'max c+s',mx_cs,'D range',Dmin,Dmax)
print('stars: low',S['lo'],'high',S['hi'],'last cell with s>1e-5',lastS)
# ---- far law
for t in (0,1):
    tt={p:sum(far.get((p,t,o),0) for o in range(-60,61)) for p in PARTS}
    fl={p:sum(-o*far.get((p,t,o),0) for o in range(-60,61)) for p in PARTS}
    par=[sum(far.get((p,t,o),0) for p in PARTS for o in range(-60,61) if o%2==e) for e in (0,1)]
    print('far triangle',t,'totals',tt,'flux sum(j-i)',fl,'all',sum(fl.values()),'parity',par)
# ---- margin
mu=0.0012; m=9; where=None
for i in range(11,CMAX):
    if not free(i): continue
    for j in range(21,CMAX):
        if abs(i-j)>42: continue
        for t in (0,1):
            if i+j+t<36: continue
            for p in PARTS:
                if T(p,t,i,j)<m: m=T(p,t,i,j); where=(p,t,i,j)
mpsi=min(ps(p,s) for p in PARTS for s in range(50,81))
print('margin table',m,where,'thin',mpsi,'need',mu)
F=[i for i in range(11,CMAX) if free(i)]
def common(a,b,other):
    return sum(1 for j in other if abs(a-j)<=42 and abs(b-j)<=42 and a+j>=39 and b+j>=39)
H=list(range(21,CMAX))
lo=min((common(F[k],F[k+1],H),F[k],F[k+1]) for k in range(len(F)-1) if F[k]<150)
hi=min((common(j,j+1,F),j) for j in range(21,150))
print('common partners low',lo,'high',hi)
print('far-law margin',0.1/50)
