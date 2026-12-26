"""INNER4: conds.py against the joints of layouts.py. Random piece sizes; whenever all conditions of an option hold, every joint of the layout must be solvable, for every place in B that the option leaves open
and both values 0, 1 of the ones it fixes; joints between two pieces other than B must offer two consecutive values.
A far end keeps off the last place of its side, except M2 in L6, which may stand on it (section 3)."""
import random,sys
from layouts import T as TABLE
from conds import F
import conds
mu=lambda m:max(4,26*(m[0]+m[1])//100-3) if m[0]+m[1]<=38 else 26*(m[0]+m[1])//100-3
#          near at e, near at f: which of alpha, abar, beta, bbar must be 0/1
FIX={'L0':('','p'),'S':('','p'),'L1':('',''),'L2':('','d'),'L4':('',''),'L6':('','p'),'L7':('','p'),'W':('d',''),'R2':('d','p'),'I':('p','')}
def test(g,name,scale):
    order,stack,J=TABLE[name]; P={}
    for q in order:
        n=g.randrange(5,35) if q=='B' else int(scale**g.random()*30); r=g.uniform(1/3,2/3); a=round(n*r); P[q]=(max(1,a),max(1,n-a))
    P['Y']=tuple(int(v*g.choice([1,3,10])) for v in P['Y']); be=(g.randrange(P['B'][0]),g.randrange(P['B'][1])); args=[P[q] for q in order]; good=0; bad=[]
    for (nm,cs),(_,c2) in zip(F[name](*args,be,mu,lambda lo,hi:lo),F[name](*args,be,mu,lambda lo,hi:hi)):
        if min(cs)<0 or min(c2)<0: continue
        good+=1; core=nm[len(name):] if nm.startswith(name) else nm[1:]
        # which sides did the option fix? try all sides of all cut steps that agree with the letters of its name
        want={}                                    # (piece, end) -> side
        long=[q for q in order if q in 'MN']; lastp=order[-2] if order[-2]!='B' else None
        L=[c for c in core if c in 'RO']; sd=['RO'.index(c) for c in L]
        if name=='L0': want[(lastp,1)]=sd[0]
        if name=='S': want[('B',0)],want[('M',1)]=sd
        if name=='L1': want[('B',1)],want[('M',1)]=sd
        if name in('L2','L6'): want[('M',1)],want[('N',1)]=sd
        if name=='L4':
            if len(sd)==3: want[('B',1)],want[('M',1)],want[('N',1)]=sd
            else: want[('B',1)],want[('N',1)]=sd
        if name=='L7': want[('B',0)],want[('M',1)],want[('N',1)]=sd
        if name=='W': want[('M',0)],want[('B',1)],want[('N',1)]=sd
        if name=='R2': want[('M',0)],want[('N',1)]=sd
        if name=='I': want[('M',0)],want[('B',1)]=sd
        cuts=[(order[i],order[i+1]) for i in range(len(order)-1)]
        for z in range(1<<len(cuts)):              # side of the left step of each cut
            side={}
            for i,(a,b) in enumerate(cuts): side[(a,1)]=z>>i&1; side[(b,0)]=1-(z>>i&1)
            if any(side[k]!=v for k,v in want.items()): continue
            for e01 in (0,1):
                for f01 in (0,1):
                    al=P['B'][side[('B',0)]]; bl=P['B'][side[('B',1)]]; fe,ff=FIX[name]
                    pa=be[side[('B',0)]] if not fe else (e01 if fe=='p' else al-1-e01); pf=be[side[('B',1)]] if not ff else (f01 if ff=='p' else bl-1-f01)
                    if name=='I': pf=bl-1-be[side[('B',1)]]               # there be is the depth of f
                    if name=='L6': pa=al-1-be[side[('B',0)]]              # and there the depth of e
                    if pa<0 or pf<0 or pa>=al or pf>=bl: continue
                    ok=False
                    for modes in range(4**len(long)):
                        S={}                       # (piece,end) -> interval of places
                        for q in order:
                            for end in (0,1):
                                if (q,end) in side: S[(q,end)]=(0,P[q][side[(q,end)]]-1)
                        S[('B',0)]=(pa,pa); S[('B',1)]=(pf,pf)
                        for i,q in enumerate(long):
                            md=modes//4**i%4; near=md&1; low=md>>1; m=mu(P[q])
                            for end in (0,1):
                                k=P[q][side[(q,end)]]; iv=(0,1) if end==near else (m,k-1 if name=='L6' and q=='M' else k-2); S[(q,end)]=iv if low else (k-1-iv[1],k-1-iv[0])
                        fine=True
                        for a,ka,pa_,b,kb,pb_ in J:
                            if name=='L0' and a=='X': continue              # X is Lemma 2's business
                            def iv(q,end,kind,plus): s=side[(q,end)]; lo,hi=S[(q,end)]; (lo,hi)=(lo,hi) if kind=='p' else (P[q][s]-1-hi,P[q][s]-1-lo); c=sum(P[r][s] for r in plus); return lo+c,hi+c
                            u,v=iv(a,1,ka,pa_),iv(b,0,kb,pb_); lo,hi=max(u[0],v[0]),min(u[1],v[1])
                            if hi-lo<(0 if 'B' in (a,b) else 1): fine=False; break
                        if fine: ok=True; break
                    if not ok: bad.append((name,nm,P,be,side))
    return good,bad
if __name__=='__main__':
    g=random.Random(1); N=int(sys.argv[1]) if len(sys.argv)>1 else 20000; tot=0
    for name in (sys.argv[2:] or F):
        c=0; b=[]
        for _ in range(N): x,y=test(g,name,g.choice([20,60,200])); c+=x; b+=y
        print(name,'options whose conditions hold',c,'not solvable',len(b),b[:1]); tot+=len(b)
    sys.exit(tot>0)
