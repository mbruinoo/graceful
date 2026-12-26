"""Reader B, INNER: does table.py suffice? Concrete whole numbers for the sizes of the pieces. Whenever all conditions of an option hold, and for EVERY choice of
 - the near values at B the layout is about (0 and 1 each), or any place of e, f where the layout asks nothing,
 - the parities of the far ends of the long pieces,
there must be places for all cut nodes that satisfy every joint of the Stacking Lemma, with each long piece in the reach of Theorem A'-26 (true threshold).
A joint at level i between piece a (side s, lower) and b (higher): depth in a + nodes on side s of the pieces a+1..i = place in b + nodes on the other side of the pieces i+1..b-1.    test_table.py SEED SECONDS"""
import sys,random,time,itertools
from table import *
g=random.Random(int(sys.argv[1])); lim=float(sys.argv[2]); t0=time.time(); cnt={}; bad=0
thr=lambda n:4 if n<=38 else 26*n//100-3
muU=lambda p:(sum(p)*26)//100-3 if sum(p)>38 else 4       # the integer the text uses
NEAR=dict(I=('e','p',None,None),S=(None,None,'f','p'),L0=(None,None,'f','p'),L1=(None,)*4,L2=(None,None,'f','d'),L4=(None,)*4,L6=(None,None,'f','p'),L7=(None,None,'f','p'),W=('e','d',None,None),R2=('e','d','f','p'))
def sides(lay,nm):               # sides fixed by the option's name: e, f, last/first (far) end of M, of N. Order of digits as in table.py
    d=[int(c) for c in nm if c.isdigit()]
    if lay=='I': return dict(M=d[0],f=d[1])
    if lay=='S': return dict(e=d[0],M=d[1])
    if lay=='L0': return dict(M=d[0])
    if lay=='L1': return dict(f=d[0],M=d[1])
    if lay in('L2','L6'): return dict(M=d[0],N=d[1])
    if lay=='L4': return dict(f=d[0],N=d[1]) if 'near' in nm else dict(f=d[0],M=d[1],N=d[2])
    if lay=='L7': return dict(e=d[0],M=d[1],N=d[2])
    if lay=='W': return dict(M=d[0],f=d[1],N=d[2])
    if lay=='R2': return dict(M=d[0],N=d[1])
def reach(P,sf,sl,pf,pl):
    a,b=P[sf],P[sl]; h=thr(sum(P)); 
    if not(0<=pf<a and 0<=pl<b): return False
    return any(x<=1 and y>=h for x,y in ((pf,pl),(pl,pf),(a-1-pf,b-1-pl),(b-1-pl,a-1-pf)))
while time.time()-t0<lim:
    lay=g.choice(list(NEAR)); o=ORDER[lay]; st=STACK[lay]; P={}
    for q in o:
        n=g.randint(6,40) if q=='B' else int(30*g.choice([1.1,1.5,3,8,30])**g.random()); a=round(n*g.uniform(1/3,2/3)); P[q]=[max(1,a),max(1,n-a)]
    for opt,cs in options(lay,P,[P['B'][0]-1,P['B'][1]-1],muU,0):
        c2=[c for nm,c in options(lay,P,[0,0],muU,1) if nm==opt][0]
        for zz in itertools.product((0,1),(0,1),(0,1)):          # the values "not chosen" at both extremes (the conditions are monotone in each)
            c3=[c for nm,c in options(lay,P,[zz[0]*(P['B'][0]-1),zz[1]*(P['B'][1]-1)],muU,zz[2]) if nm==opt][0]
            if min(c3)<0: break
        else:
            S=sides(lay,opt); iB=o.index('B'); ne=NEAR[lay]
            for e,f,mm in itertools.product((0,1),repeat=3):
                if S.get('e',e)!=e or S.get('f',f)!=f or ('M' in S and mm): continue
                far=dict(S); far.setdefault('M',mm); sd={('B',0):e,('B',1):f}
                for q in o[iB+1:]: sd[q,0]=1-sd[o[o.index(q)-1],1]; sd[q,1]=far.get(q,0)
                for q in reversed(o[:iB]): sd[q,1]=1-sd[o[o.index(q)+1],0]; sd[q,0]=far.get(q,0)
                be,bf=P['B'][e],P['B'][f]
                As=[g.randrange(be)] if ne[0] is None else [0,1] if ne[1]=='p' else [be-1,be-2]; Bs=[g.randrange(bf)] if ne[2] is None else [0,1] if ne[3]=='p' else [bf-1,bf-2]
                def across(j,known,val):          # joint j = (o[j],o[j+1]) at its level: the value at the other end
                    L,R=o[j],o[j+1]; lev=LEVEL[lay][j]; iL,iR=st.index(L),st.index(R); eL,eR=(L,1),(R,0); lo,hi=(eL,eR) if iL<iR else (eR,eL); a,b=min(iL,iR),max(iL,iR); assert a<lev<=b
                    A=sum(P[st[k]][sd[lo]] for k in range(a+1,lev)); C=sum(P[st[k]][sd[hi]] for k in range(lev,b)); 
                    return P[lo[0]][sd[lo]]-1-val+A-C if known==lo else P[lo[0]][sd[lo]]-1-(val+C-A)
                def walk(i,step,val,par):         # val = place of the end of o[i] looking outwards
                    k=i+step
                    if not 0<=k<len(o): return True
                    q=o[k]; j=min(i,k); near=(o[i],1 if step>0 else 0); p=across(j,near,val); a=(q,0) if step>0 else (q,1); z=(q,1) if step>0 else (q,0)
                    if not 0<=p<P[q][sd[a]]: return lay=='L0' and q=='X'       # X in L0: Lemma 2 speaks for itself
                    if q in 'XY': return True
                    return any(reach(P[q],sd[a],sd[z],p,w) and walk(k,step,w,par) for w in range(par[q],P[q][sd[z]],2))
                lng=[q for q in o if q in 'MN']
                for al in As:
                    for bt in Bs:
                        if not(0<=al<be and 0<=bt<bf): continue
                        for w in itertools.product((0,1),repeat=len(lng)):
                            cnt[lay]=cnt.get(lay,0)+1; par=dict(zip(lng,w))
                            if not(walk(iB,1,bt,par) and walk(iB,-1,al,par)):
                                bad+=1
                                if bad<5: print('BAD',lay,opt,P,(e,f),al,bt,par)
print(cnt,'bad',bad)
