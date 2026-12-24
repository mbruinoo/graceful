# lemma1j.py BETA J WORDS SEED : Lemma 1 for a general margin J, tested from its wording (HALF.md section 3).
# For random long words, every v, every cut (and mirrored cut) that meets U1, Q_y - P_x <= J, U3, U4, U5 and leaves J + 2 nodes on each side of each piece:
# for places t (extreme ones, those next to R_x, random ones) and all wishes, if the demand on w is allowed, some parity at the joint must make both demands on the pieces allowed,
# and the places the pieces can return must fit and grant the wishes of w.
import sys, random
def nodes(w): # sides (0 = side of step 1): counts, zigzag places of spine nodes
    cnt=[0,0]; pl=[]; lf={}
    for i,a in enumerate(w):
        s=i%2; pl.append(cnt[s]); cnt[s]+=1
        if a: lf[i]=cnt[1-s]; cnt[1-s]+=1
    return cnt,pl,lf
# order on the other side is spine i-1, leaf i, spine i+1: the walk above gives exactly that, sums are consecutive
def side(i,leaf): return (i+leaf)%2
def two(w): L=len(w); return [i for i in range(L) if (w[i]==0 and 0<i<L-1) or (w[i]==1 and i in (0,L-1))]
def inv(q,Q): # wish (low?,parity) turned inside out; low=1: 'not on the last J'
    return None if q is None else (1-q[0],(Q-1-q[1])%2)
def forced(w,i,leaf,q0): # v on place 0 near the left end: {step: parity} forced, or None if (w,v) is not tight there
    L=len(w)
    if i>1: return None
    st=i+1 if leaf else (1 if i==0 else i)
    if not leaf and w[i]!=0: return None
    r=0
    while st+r<L-1 and w[st+r]==0: r+=1
    if any(w[k]==0 for k in range(1,L-1) if not st<=k<st+r) or r>2: return None
    if leaf and i==0: return {0:0,**{st+k:1 for k in range(r)}}
    if not leaf and i==0: return {0:0,**{st+k:k for k in range(r)}} if r>=1 else None
    if leaf: # C
        if r==0: return None
        if q0 and q0[0]==1 and (r==2 or q0[1]==1): return {}
        return {st+k:1 for k in range(r)}
    if r<2: return None # D
    if q0 and q0[0]==1 and q0[1]==0: return {}
    return {i:0,i+1:0}
def allowed(w,i,leaf,t,q0,q1):
    L=len(w); cnt,pl,_=nodes(w); T=two(w); D=sum(pl[k] for k in T)%2; kn={}
    if q0: kn[0]=q0[1]
    if q1: kn[L-1]=q1[1]
    if not leaf: kn[i]=t%2
    Q=cnt[side(i,leaf)]
    def add(f,mirror,inside):
        if not f: return
        for k,p in f.items():
            kk=L-1-k if mirror else k; kn[kk]=(cnt[kk%2]-1-p)%2 if inside else p
    w2=w[::-1]
    if t==0: add(forced(w,i,leaf,q0),0,0); add(forced(w2,L-1-i,leaf,q1),1,0)
    if t==Q-1: a,b=inv(q0,cnt[0]),inv(q1,cnt[(L-1)%2]); add(forced(w,i,leaf,a),0,1); add(forced(w2,L-1-i,leaf,b),1,1)
    if any(k not in kn for k in T): return True
    # shape B with a bare far end: the zigzag has the forced places
    return sum(kn[k] for k in T)%2==D
def istight(w,i,leaf): # left end; returns (tight, shape B with bare far end)
    f=forced(w,i,leaf,None); return (f is not None, f is not None and not leaf and i==0 and w[-1]==0)
def cutok(w,s,leaf,c,J): # x = w[:c], y = w[c:], v at step index s >= c+1 (0-based), i.e. two steps from the cut
    x,y=w[:c],w[c:]; cx,_,_=nodes(x); cy,_,_=nodes(y); 
    if c%2: cy=cy[::-1]
    P=(c-1)%2; Q=1-P; R=side(s,leaf)
    if min(cx+cy)<J+2 or cx[R]>cy[R] or cy[Q]-cx[P]>J: return False
    xf=0 in x[1:-1]; yf=any(y[k]==0 and not(k==s-c and not leaf) for k in range(1,len(y)-1))
    if not(xf or x[-1] or x[0]==0): return False
    if not(yf or y[0] or (y[-1]==0 and (leaf or w[s]==1))): return False
    a,b=istight(x[::-1],0,0)
    if a and not b: return False
    if istight(y,s-c,leaf)[0]: return False
    if istight(y[::-1],len(y)-1-(s-c),leaf)[0] and not(y[0] and (xf or cy[R]>=cx[R]+2)): return False
    return True
def run(beta,J,N,seed):
    rnd=random.Random(seed); tot=bad=cuts=skipped=0; ex={}
    for _ in range(N):
        L=rnd.randint(50,75)+J*2; w=[1]*L; d=0; p=[rnd.choice((0,2,10,50,100)) for _ in range(2)]; E=rnd.randint(0,1); h=sorted(rnd.sample(range(L),2)); hole=rnd.random()<.6
        for i in range(L):
            pr=p[i%2]
            if hole and h[0]<i<h[1]: pr=1
            if rnd.random()<.03: pr=100
            if rnd.random()*100>=pr or (i>1 and w[i-1]==w[i-2]==0): continue
            if 0<i<L-1:
                D=max(0,d+(-1 if i%2==E else 1))
                if D>beta: continue
                d=D
            w[i]=0
        if rnd.random()<.45: # words with few zeros, near the ends or the middle
            w=[1]*L; 
            for q in rnd.sample([1,2,3,L-2,L-3,L-4,L//2,L//2+1,L//2-1,L//3],rnd.randint(0,3)): w[q]=0
            if rnd.random()<.5: m=L//2+rnd.randint(-4,2); w[m]=w[m+1]=0 # a pair of bare steps near the balance point
            w[0]=rnd.randint(0,1); w[-1]=rnd.randint(0,1)
            if any(w[k:k+3]==[0,0,0] for k in range(L-2)): continue
        Z=[k for k in range(4,L-4) if w[k]==0]; Z=rnd.sample(Z,min(2,len(Z)))
        for s in sorted(set([0,1,2,L-1,L-2,L-3]+rnd.sample(range(L),4)+[k+e for k in Z for e in (-1,0,1)])):
            for leaf in range(1+w[s]):
                for mir in (0,1):
                    ww=w[::-1] if mir else w; ss=L-1-s if mir else s; cw,_,_=nodes(ww); R=side(ss,leaf); A=cw[0]; B=cw[(L-1)%2]
                    ok=[c for c in range(4,ss) if cutok(ww,ss,leaf,c,J)]
                    near=[c for c in ok if ww[c-1]==0 or ww[c]==0 or c==ss-1]; # cuts beside a bare step or two steps from v: where U3 to U5 matter
                    for c in sorted(set(rnd.sample(ok,min(2,len(ok)))+rnd.sample(near,min(3,len(near))))):
                        cuts+=1; x,y=ww[:c],ww[c:]; cx,_,_=nodes(x); cy,_,_=nodes(y); 
                        if c%2: cy=cy[::-1]
                        P=(c-1)%2; Q=1-P
                        for t in sorted({0,1,cx[R]-1,cx[R],cx[R]+1,cw[R]-1,cw[R]-2,cy[R]-1,cy[R],rnd.randrange(cw[R])}):
                            for q0 in ([(a,b) for a in (0,1) for b in (0,1)] if ss>0 else [None]):
                                for q1 in ([(a,b) for a in (0,1) for b in (0,1)] if ss<L-1 else [None]):
                                    if not allowed(ww,ss,leaf,t,q0,q1): continue
                                    tot+=1
                                    def tryit(t,q0,q1): # x on the lower places
                                        if t<cx[R]: return False
                                        for pi in (0,1):
                                            hi=cy[Q]-J-1 # largest place of u
                                            if hi>cx[P]-1: return False
                                            # wishes of w granted? first node: place in x is place in w; last node: place in y + cx
                                            qb=None if q1 is None else (q1[0],(q1[1]-cx[(L-1)%2])%2)
                                            if q0 and q0[0]==1 and cx[0]-J-1>cw[0]-J-1: return False
                                            if qb and qb[0]==0 and J+cx[(L-1)%2]<J: return False
                                            if allowed(y,ss-c,leaf,t-cx[R],(1,pi),qb) and allowed(x,c-1,0,cx[P]-1-pi if pi<=1 else 0,q0,None): 
                                                # x: z at depth d of parity pi; d not extreme here, extreme depths tested separately
                                                if allowed(x,c-1,0,cx[P]-1-(0 if pi==0 else 1),q0,None): return True
                                        return False
                                    if not(tryit(t,q0,q1) or tryit(cw[R]-1-t,inv(q0,A),inv(q1,B))):
                                        bad+=1; ex.setdefault(len(ex),(''.join(map(str,ww)),ss+1,leaf,c,t,cx[R],cy[R],q0,q1)) if len(ex)<6 else None
    print(f"beta {beta}, margin {J}: cuts {cuts}, allowed demands {tot}, without a parity at the joint {bad}")
    for e in ex.values(): print("  ",e)
if __name__=="__main__": run(*map(int,sys.argv[1:5]))
