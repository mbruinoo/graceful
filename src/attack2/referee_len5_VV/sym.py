import re, sys
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
a,u=sp.symbols('a u',integer=True)
TR=standard_transformations+(implicit_multiplication_application,)
def P(s):
    s=s.replace('−','-').strip()
    return sp.expand(parse_expr(s,local_dict={'a':a,'u':u},transformations=TR))
txt=open('/home/user/graceful/src/attack2/explore/spiderEq5/REPORT.md',encoding='utf8').read()
# ---- tables
fam={}  # r -> {leg:(nums,labs)}
umax={'3a+3':{'A':a,'B':a,'C':a},'3a+4':{'A':a,'B':a,'C':a+1},'3a+5':{'A':a+1,'B':a+1,'C':a}}
msize={'3a+3':15*a+15,'3a+4':15*a+20,'3a+5':15*a+25}
tabpart=txt.split('**Small cases')[0]
cur=None
for line in tabpart.splitlines():
    m=re.match(r'\*\*K = (3a\+\d)',line)
    if m: cur=m.group(1); fam[cur]={}; continue
    m=re.match(r'\| (A_u|B_u|C_u|T1|T2|T3) \| (.*?) \| (.*?) \|$',line)
    if m and cur:
        fam[cur][m.group(1)[0] if m.group(1)[1]=='_' else m.group(1)]=([P(x) for x in m.group(2).split(',')],[P(x) for x in m.group(3).split(',')])
for r in fam: assert len(fam[r])==6 and all(len(v[0])==5==len(v[1]) for v in fam[r].values()),r
ok=True
def bad(*x):
    global ok; ok=False; print('PROBLEM',*x)
# ---- step 1 moves
signs={}
for r,F in fam.items():
    for L,(n,x) in F.items():
        prev=0; sg=''
        for j in range(5):
            d=sp.expand(x[j]-prev)
            if sp.expand(d-n[j])==0: sg+='+'
            elif sp.expand(d+n[j])==0: sg+='-'
            else: bad('move',r,L,j,d,n[j]); sg+='?'
            prev=x[j]
        signs[(r,L)]=sg
print('signs',signs)
# ---- step 1b decreases
def pos_check(r,L,j,f):
    f=sp.expand(f)
    if L in 'ABC':
        c=0 if umax[r][L]==a else 1
        g=sp.expand(f.subs(a,u-c+sp.Symbol('t')))
        t=sp.Symbol('t')
        f0=g.subs({u:1,t:0}); cu=sp.diff(g,u); ct=sp.diff(g,t)
        if not(f0>0 and cu>=0 and ct>=0): bad('decrease not provably positive',r,L,j,f,'g',g)
        return f
    else:
        if not (f.subs(a,0)>0 and sp.diff(f,a)>=0): bad('decrease patch',r,L,j,f)
        return f
for r,F in fam.items():
    for L,(n,x) in F.items():
        print(r,L,[pos_check(r,L,j,n[j-1]-n[j]) for j in range(1,5)])
# ---- step 2 tilings
sect=txt.split('**2. Number tiling')[1]
numsec,rest=sect.split('**3. Label tiling')
labsec,_=rest.split('**4. Decrease')
def parse_tiling(sec):
    out={}
    for line in sec.splitlines():
        m=re.match(r'- \*\*(3a\+\d):\*\* (.*)$',line.strip())
        if m:
            pcs=[p.strip().rstrip('.') for p in m.group(2).split(';')]
            out[m.group(1)]=pcs
    return out
def check_tiling(kind,sec):
    T=parse_tiling(sec)
    idx=0 if kind=='num' else 1
    for r,pcs in T.items():
        F=fam[r]; cnt={(f,l):0 for f in 'ABC' for l in range(1,6)}
        pat={(T_,j):0 for T_ in('T1','T2','T3') for j in range(5)}
        pos=sp.Integer(1)
        for p in pcs:
            m=re.match(r'^\[(.+?),(.+?)\]\s+(.*)$',p)
            if m:
                x,y=P(m.group(1)),P(m.group(2)); mem=[(s[0],int(s[1])) for s in m.group(3).split('+')]
                sl=[];mins=[];maxs=[];ns=[]
                for (f,l) in mem:
                    cnt[(f,l)]+=1
                    e=F[f][idx][l-1]; n=umax[r][f]
                    s=sp.diff(e,u); sl.append(s)
                    v1=e.subs(u,1); vn=sp.expand(e.subs(u,n))
                    if s>0: mins.append(v1);maxs.append(vn)
                    else: mins.append(vn);maxs.append(v1)
                    ns.append(n)
                if len(mem)==1:
                    if abs(sl[0])!=1: bad('slope',r,p,sl)
                    if sp.expand(mins[0]-x)!=0 or sp.expand(maxs[0]-y)!=0: bad('endpoints',kind,r,p,'formula',mins[0],maxs[0])
                else:
                    if any(abs(s)!=2 for s in sl): bad('slope',r,p,sl)
                    # order: which starts at x
                    d=sp.expand(mins[1]-mins[0])
                    if d==1: first=0
                    elif d==-1: first=1
                    else: bad('pair parity/start',r,p,d); continue
                    sec_=1-first
                    if sp.expand(mins[first]-x)!=0: bad('pair start',kind,r,p,mins[first],x)
                    if sp.expand((y-x+1)-ns[0]-ns[1])!=0: bad('pair count',kind,r,p)
                    df=sp.expand(ns[first]-ns[sec_])
                    if df not in (0,1): bad('pair count diff',r,p,df)
                    # top end
                    top=max_ = None
                    # last element is y; belongs to first if df==1 else second
                    last_ = maxs[first] if df==1 else maxs[sec_]
                    if sp.expand(last_-y)!=0: bad('pair top',kind,r,p,last_,y)
                    # also other top = y-1
                    other = maxs[sec_] if df==1 else maxs[first]
                    if sp.expand(other-(y-1))!=0 and not (ns[first]==0 or ns[sec_]==0): pass
                st,en=x,y
                if sp.expand(st-pos)!=0: bad('gap/overlap',kind,r,p,'expected start',pos,'got',st)
                pos=sp.expand(en+1)
            else:
                m=re.match(r'^(.*?)\s+(T[123])$',p)
                if not m: bad('unparsed',p); continue
                for vs in m.group(1).split(','):
                    v=P(vs); 
                    ms=[j for j in range(5) if sp.expand(F[m.group(2)][idx][j]-v)==0]
                    if len(ms)!=1: bad('patch value not in leg',kind,r,p,vs); continue
                    pat[(m.group(2),ms[0])]+=1
                    if sp.expand(v-pos)!=0: bad('gap/overlap',kind,r,p,'expected',pos,'got',v)
                    pos=sp.expand(pos+1)
        if sp.expand(pos-1-msize[r])!=0: bad('end',kind,r,pos-1)
        if any(c!=1 for c in cnt.values()): bad('family level count',kind,r,[k for k,c in cnt.items() if c!=1])
        if any(c!=1 for c in pat.values()): bad('patch count',kind,r,[k for k,c in pat.items() if c!=1])
        print(kind,r,'pieces',len(pcs),'ended at',sp.expand(pos-1))
check_tiling('num',numsec); check_tiling('lab',labsec)
print('SYMBOLIC OK' if ok else 'SYMBOLIC PROBLEMS')
