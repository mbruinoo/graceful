#!/usr/bin/env python3 -B
"""Referee MM: test Lemma 1 (window lemma), counting formulas (1),(2), and Lemma 3.1/3.2 on every deal in a deal file.
Input lines: L a b c p1..pL   (centre p0 = 0).   usage: check_window.py dealfile"""
import sys, collections
from bisect import bisect_left
fails = collections.Counter(); examples = {}
def bad(tag, deal, info=''):
    fails[tag]+=1
    if tag not in examples: examples[tag]=(deal,info)
stats = collections.Counter()
nonalt=[]; turn_info=[]
def spiral_over(X):
    n=len(X); out=[X[0]]; lo=1; hi=n-1; up=True
    while lo<=hi:
        if up: out.append(X[hi]); hi-=1
        else: out.append(X[lo]); lo+=1
        up = not up
    return out
def faces(m,holes):
    H=set(holes); X=[x for x in range(m+1) if x not in H]; n=len(X)
    nlo=(n+1+1)//2   # ceil((N+1)/2), N+1=n
    nlo=-(-n//2)
    Lo=X[:nlo]; Hi=X[nlo:]
    res={}
    for h in holes:
        if h<Lo[-1]:
            j=sum(1 for x in Lo if x<h)
            f=sorted(Hi,reverse=True)[j-1]; side='L'
        elif h>Hi[0]:
            j=sum(1 for x in Hi if x>h)
            f=X[j]; side='H'   # x_j
        else:
            f=Lo[-1]; side='C'; j=None
        res[h]=(side,j,f,abs(f-h))
    return X,Lo,Hi,nlo,res
def window_checks(deal, L,a,b,c,p):
    m=L+3; e=abs(c-b); S={a,b,e}; holes={a,b,c}
    d=[None]+[abs(p[i]-p[i-1]) for i in range(1,L+1)]
    # max alternating prefix
    kmax=0
    for i in range(1,L+1):
        up = p[i]>p[i-1]
        if up == (i%2==1): kmax=i
        else: break
    for k in range(1,kmax+1):
        stats['prefixes']+=1
        lo=min(p[k-1],p[k]); hi=max(p[k-1],p[k]); D=hi-lo
        if D!=d[k]: bad('D!=d_k',deal,(k,))
        if D in S: bad('D in S',deal,(k,))
        # nesting: lows increase highs decrease
        visited=set(p[:k+1])
        U=[u for u in range(m+1) if (u<lo or u>hi) and u not in visited]
        Uset=set(U)
        s=sum(1 for x in S if x>D)
        # (a)
        for j in range(0,k-1):
            if not (p[j]<lo or p[j]>hi): bad('(a)',deal,(k,j))
        if len(U)!=s: bad('(b)|U|=s',deal,(k,len(U),s))
        lows=[p[i] for i in range(0,k+1,2)]
        highs=[p[i] for i in range(1,k+1,2)]
        sig={}; ok=True; dl={}
        for u in U:
            if u<lo:
                # between consecutive lows
                idx=bisect_left(lows,u)   # lows increasing; p_{2i}<u<p_{2i+2}
                i=idx-1
                if i<0 or idx>=len(lows) or not(2*i+2<=k): bad('(b)locate-lo',deal,(k,u)); ok=False; continue
                q=p[2*i+1]; sig[u]=q-u
                dd=1+sum(1 for x in U if x<u)-sum(1 for x in U if x>q)
                dl[u]=dd
                if sig[u]!=m-2*u+dd: bad('(d)formula',deal,(k,u))
                if not -1<=dd<=3: bad('(d)range',deal,(k,u,dd))
            else:
                if u>p[1]:
                    i=0
                else:
                    # highs decreasing: p_{2i+1}<u<p_{2i-1}
                    i=None
                    for ii in range(1,(k+1)//2+1):
                        if 2*ii+1<=k and p[2*ii+1]<u<p[2*ii-1]: i=ii;break
                    if i is None: bad('(b)locate-hi',deal,(k,u)); ok=False; continue
                sig[u]=u-p[2*i]
                dd=sum(1 for x in U if x>u)-sum(1 for x in U if x<p[2*i])
                dl[u]=dd
                if sig[u]!=2*u-m+dd: bad("(d')formula",deal,(k,u))
                if not -2<=dd<=2: bad("(d')range",deal,(k,u,dd))
        if ok:
            tgt=sorted(x for x in S if x>D)
            if sorted(sig.values())!=tgt: bad('(b)bijection',deal,(k,sorted(sig.values()),tgt))
        Ulo=sum(1 for u in U if u<lo); Uhi=len(U)-Ulo
        v=lo+hi-m
        if v!=Ulo-Uhi+(1 if k%2==0 else 0): bad('(c)identity',deal,(k,))
        if not -3<=v<=4: bad('(c)range',deal,(k,v))
        stats['range_lo+hi-m_min']=min(stats.get('range_lo+hi-m_min',99),v)
        stats['range_lo+hi-m_max']=max(stats.get('range_lo+hi-m_max',-99),v)
        if k<L:
            if L-k!=D+s-4: bad('(1)',deal,(k,L-k,D+s-4))
            us=[D-1-d[k+1]]+[d[k+j]-1-d[k+j+1] for j in range(1,L-k)]
            if min(us)<0: bad('u_j<0',deal,(k,))
            if sum(us)>3-s: bad('(2)',deal,(k,sum(us),3-s))
            # also: shorts below D count
            if sum(1 for x in S if x<D)!=3-s: bad('(2)count',deal,(k,))
            # free labels
            seen=set(p[k+1:])
            F=[u for u in U if u in seen]; f=len(F)
            t=sum(1 for x in holes if (x<lo or x>hi))
            if s!=t+f: bad('s=t+f',deal,(k,s,t,f))
    return kmax
def spiral_checks(deal,L,a,b,c,p):
    m=L+3; e=abs(c-b); S=sorted([a,b,e]); holes=sorted([a,b,c])
    X,Lo,Hi,nlo,fc=faces(m,holes)
    if p!=spiral_over(X): bad('3.1 spiral',deal); return
    stats['spiral_deals']+=1
    shadows=sorted(fc[h][3] for h in holes)
    if shadows!=S: bad('SpiralLemma shadows',deal,(shadows,S))
    cnt_lt=lambda h: sum(1 for x in holes if x<h)
    cnt_gt=lambda h: sum(1 for x in holes if x>h)
    for h in holes:
        side,j,f,sh=fc[h]
        crit=h-cnt_lt(h)
        cs='L' if crit<nlo else ('C' if crit==nlo else 'H')
        if cs!=side: bad('3.2 side criterion',deal,(h,side,cs))
        if side=='L':
            dl=1+cnt_lt(h)-cnt_gt(f)
            if sh!=m-2*h+dl or not -1<=dl<=3: bad('3.2 low',deal,(h,dl))
            if not 1<=j<=nlo-1: bad('3.2 low j',deal)
        elif side=='H':
            dl=cnt_gt(h)-cnt_lt(f)
            if sh!=2*h-m+dl or not -2<=dl<=2: bad('3.2 high',deal,(h,dl))
        else:
            kk=2*h-m
            ok = (-2<=kk<=2) if m%2==0 else (-1<=kk<=3)
            if not ok: bad('3.2 core 2h-m',deal,(h,kk))
            if sh>3: bad('3.2 core shadow',deal,(h,sh))
            if sh!=h-Lo[-1]: bad('3.2 core shadow=h-maxLo',deal)
def main(fn):
    cnt=collections.Counter(); byL=collections.Counter()
    for line in open(fn):
        v=list(map(int,line.split())); L,a,b,c=v[:4]; p=[0]+v[4:]
        assert len(p)==L+1
        deal=(L,a,b,c)
        byL[L]+=1
        kmax=window_checks(deal,L,a,b,c,p)
        if kmax==L:
            spiral_checks(deal,L,a,b,c,p)
        else:
            lo=min(p[kmax-1],p[kmax]); hi=max(p[kmax-1],p[kmax]); D=hi-lo
            turn='lo' if kmax%2==0 else 'hi'
            nonalt.append((L,a,b,c,kmax,D,turn))
    Ls=sorted(byL); 
    print('file',fn,'deals',sum(byL.values()),'L range with deals',Ls[0],Ls[-1])
    print('prefix tests',stats['prefixes'],'spiral deals',stats['spiral_deals'])
    print('range of lo+hi-m seen:',stats['range_lo+hi-m_min'],stats['range_lo+hi-m_max'])
    print('FAIL counts:',dict(fails) if fails else 'none')
    for k,(dl,info) in examples.items(): print('  example',k,dl,info)
    print('non-alternating deals:',len(nonalt),'largest L:',max(x[0] for x in nonalt) if nonalt else None)
    print('  D at first turn: max',max(x[5] for x in nonalt) if nonalt else None,'dist',sorted(collections.Counter(x[5] for x in nonalt).items()))
    print('  turn side',collections.Counter(x[6] for x in nonalt))
    print('  L values of nonalternating:',sorted(set(x[0] for x in nonalt)))
    nod=[L for L in range(3,max(Ls)+1) if byL[L]==0]
    print('L with no deal (3..%d):'%max(Ls),nod)
    open('/tmp/mm_why44/nodeal_'+fn.split('/')[-1],'w').write(' '.join(map(str,nod)))
    return byL
if __name__=='__main__': main(sys.argv[1])
