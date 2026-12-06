import json,glob,sys
from fractions import Fraction
from itertools import permutations
def hyp(J,A,q,core,verbose=False):
    """independent check of T,B,S,K,P,O; returns dict of booleans"""
    hubtop = (A%2==1)
    cs=[st[0] for st in core]; leaves=[st[1] for st in core]; ds=[st[2] for st in core]
    s=sum(1 for L in leaves for (sm,x) in L if sm)
    tot=J*(A+q); K=tot-s
    # sides of path coords
    top=[];bot=[]
    for c in cs:
        for k in range(1,A+1):
            (top if k%2==1 else bot).append(c[k-1])
    for c,L in zip(cs,leaves):
        for sm,x in L:
            onTop = hubtop if sm else (not hubtop)
            (top if onTop else bot).append(x)
    T=len(top);B=len(bot)
    r={}
    r['T']=sorted(top)==list(range(T)); r['B']=sorted(bot)==list(range(1,B+1))
    r['S']=sorted(abs(c[-1]-x) for c,L in zip(cs,leaves) for sm,x in L if sm)==list(range(1,s+1))
    co=[]
    for c,L in zip(cs,leaves):
        p=[0]+list(c)
        co+= [p[k-1]+p[k] for k in range(1,A+1)]
        co+= [c[-1]+x for sm,x in L if not sm]
    r['K']=sorted(co)==list(range(K))
    r['dl']=sorted(ds)==list(range(s+1,s+J+1))
    tgt=list(range(T,T+J)) if hubtop else list(range(B+1,B+J+1))
    r['P']=r['dl'] and sorted(c[-1]+d for c,d in zip(cs,ds))==tgt
    O=True
    for c,L in zip(cs,leaves):
        for k in range(3,A+1):
            if not c[k-1]>c[k-3]: O=False
        for sm,x in L:
            if not sm and not x>(c[A-2] if A>=2 else 0): O=False
    r['O']=O
    return r,s,T,B
def Dn(core):
    return sum(max(0,c[-1]-x) for c,L,_ in core for sm,x in L)
if __name__=="__main__":
    files=sorted(glob.glob('../explore/stems3/certs_*.jsonl'))+['../referee_stems_M/certs_A3q1_mixed.jsonl']
    n=0;nsame=0;bad=0;allhyp=0;lines=0
    for f in files:
        for line in open(f):
            d=json.loads(line); lines+=1
            J,A,q,core=d['J'],d['A'],d['q'],d['core']
            r,s,T,B=hyp(J,A,q,core)
            if all(r.values()): allhyp+=1
            else: print('HYP FAIL',f,J,A,q,r)
            # all leaves on hub's side?
            if all(sm for st in core for sm,x in st[1]):
                nsame+=1
                dn=Dn([ (st[0],st[1],st[2]) for st in core])
                want=Fraction(A*J*(J-1),8)
                ok = (dn==want)
                # hole bound
                if not ok: bad+=1; print('IDENTITY FAIL',f,J,A,q,dn,want)
                print(f.split('/')[-1],'J',J,'A',A,'q',q,'Dn',dn,'AJ(J-1)/8',want,'ok',ok,'bound',((12-A)*J-8)*(J-1)>=0)
    print('lines',lines,'all hyps hold',allhyp,'same-side cores',nsame,'identity failures',bad)
