"""Referee A on INNER4: the size conditions of cert.py (lay_*) with concrete numbers, against the joints of stack.py (tested there from the definition) and A'-26 with its true threshold.
Whenever all conditions of an option hold: for every side not named by the option, both near values at B and every parity of the last step of each long piece, all joints must be solvable. cond_test.py SEED SECONDS"""
import sys,random,time,re,itertools
seed,lim=int(sys.argv[1]),float(sys.argv[2]); sys.argv=['x','900','0','14000','1']
import cert
src=open('stack.py').read(); ns={}; a=src.index("ORD="); b=src.index("SM=["); exec(src[a:b],ns); ORD,J=ns['ORD'],ns['J']
th=lambda n: 4 if n<=38 else 26*n//100-3
const=lambda p: (cert.Lin({'n':cert.Q(p[0])}),cert.Lin({'n':cert.Q(p[1])}))
NEAR={'L0':(None,'p'),'S':(None,'p'),'L1':(None,None),'L2':(None,'d'),'L4':(None,None),'L6':(None,'p'),'L7':(None,'p'),'W':('d',None),'R2':('d','p'),'I':('p',None)}
g=random.Random(seed); cnt={}; bad=0; t0=time.time()
def grant(sz,sf,sl,pf,pl):
    F,G=sz[sf],sz[sl]; T=th(sum(sz)); df,dl=F-1-pf,G-1-pl
    return 0<=pf<F and 0<=pl<G and ((pf<2 and pl>=T) or (pl<2 and pf>=T) or (df<2 and dl>=T) or (dl<2 and df>=T))
while time.time()-t0<lim:
    name=g.choice(list(NEAR)); order,stack=ORD[name]; order=order.replace(' ',''); P={}
    for q in order:
        n=g.randint(6,30) if q=='B' else int(30*g.choice([1.2,3,8,20])**g.random()); r=g.uniform(1/3,2/3); u=round(n*r); P[q]=(max(1,u),max(1,n-u))
    be=(g.randrange(P['B'][0]),g.randrange(P['B'][1])); args=[]
    for q in order:
        args.append(const(P[q]))
        if q=='B': args.append(const(be))
    for opt,cs in getattr(cert,'lay_'+name)(*args):
        if any(cert.least(c)[2]<0 for c in cs): continue
        d=[int(x) for x in re.sub('[a-z]','',opt)]; near='near' in opt
        # sides: e, f of B; last step of the long pieces (right of B) or first step (left of B)
        lng=[q for q in order if q in 'MN']; e=f=None; far={}
        if name=='L0': far['M']=d[0]
        elif name=='S': e,far['M']=d
        elif name=='L1': f,far['M']=d
        elif name in('L2','L6'): far['M'],far['N']=d
        elif name=='L4':
            if near: f,far['N']=d
            else: f,far['M'],far['N']=d
        elif name=='L7': e,far['M'],far['N']=d
        elif name=='W': far['M'],f,far['N']=d
        elif name=='R2': far['M'],far['N']=d
        elif name=='I': far['M'],f=d
        for e1,f1,m1 in itertools.product((0,1),(0,1),(0,1)):
            if (e is not None and e1!=e) or (f is not None and f1!=f): continue
            fr=dict(far)
            if 'M' not in fr: fr['M']=m1
            elif m1: continue
            for k1,k2 in itertools.product((0,1),(0,1)):
                Be,Bf=P['B'][e1],P['B'][f1]; al=be[e1] if name not in('L0','L6') else Be-1-be[e1]; bt=be[f1] if name!='I' else Bf-1-be[f1]; ne,nf=NEAR[name]      # in I the condition is about the DEPTH of f, in L0, L6 about the depth of e
                if ne: al=k1 if ne=='p' else Be-1-k1
                elif k1: continue
                if nf: bt=k2 if nf=='p' else Bf-1-k2
                elif k2: continue
                if not(0<=al<Be and 0<=bt<Bf): continue
                side={('B',0):e1,('B',1):f1}; i=order.index('B')
                for q in order[i+1:]: side[q,0]=1-side[order[order.index(q)-1],1]; side[q,1]=fr.get(q,0)
                for q in reversed(order[:i]): side[q,1]=1-side[order[order.index(q)+1],0]; side[q,0]=fr.get(q,0)
                val0={('B',0):al,('B',1):bt}
                def other(j,val):       # the place forced at the other end of joint j
                    l,r,low,ad,ap=j; sl,sr=side[l,1],side[r,0]
                    A=sum(P[k][sl if low==l else sr] for k in ad); C=sum(P[k][sr if low==l else sl] for k in ap); lo,up=((l,1),(r,0)) if low==l else ((r,0),(l,1)); Lz=P[lo[0]][side[lo]]
                    if lo in val: return up,Lz-1-val[lo]+A-C
                    return lo,Lz-1-(val[up]+C-A)
                js={(j[0],j[1]):j for j in J[name]}
                def rec(q,step,val,want):   # walk outwards from B
                    k=order.index(q)+step
                    if not 0<=k<len(order): return True
                    nq=order[k]; j=js[(q,nq) if step>0 else (nq,q)]; key,p=other(j,val); sz=P[nq]
                    if not 0<=p<sz[side[key]]: return name=='L0' and nq=='X'      # X in L0: Lemma 2
                    if nq in 'XY': return True      # (a place of X or Y; Statement N)
                    fe=(nq,1) if step>0 else (nq,0)
                    for z in range(want[nq],sz[side[fe]],2):
                        if (grant(sz,side[key],side[fe],p,z)) and rec(nq,step,{**val,key:p,fe:z},want): return True
                    return False
                for w in itertools.product((0,1),repeat=len(lng)):
                    want=dict(zip(lng,w)); cnt[name]=cnt.get(name,0)+1
                    if not(rec('B',1,val0,want) and rec('B',-1,val0,want)): bad+=1; bad<6 and print('BAD',name,opt,P,be,(e1,f1),k1,k2,want)
print(cnt,'bad',bad)
