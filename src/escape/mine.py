"""What the towers found by ./tower do. mine.py out/t_* : per tower, 3-steps per leaf; for lines of 20 nodes and more: the longest bracket a
3-step touches as a share of n, share of lines with a nest of 4 or more nodes, its depth, share of 3-steps lying inside such a nest."""
import sys
from collections import Counter
def nests(W):
    par={};P={}
    for w in W:
        q=0
        for z in w: P[abs(z-q)]=min(z,q);q=z
    N=len(P);o=[]
    lo=10**9;hi=-1
    for m in range(2,N):
        lo=min(lo,P[m-1]);hi=max(hi,P[m-1]+m-1)
        if lo==0: break
        if hi-lo+1!=m: continue
        a=P[m];b=a+m;ia=lo<=a<=hi;ib=lo<=b<=hi
        if ia==ib or not all(P[l]<lo and P[l]+l>hi for l in range(m+1,N+1)): continue
        o.append((m,(a-lo) if ia else hi-b))
    return P,o
for f in sys.argv[1:]:
    L=open(f).read().split('\n')
    if not L[0].startswith('FOUND'): continue
    T=[]
    for l in L[1:]:
        if l.strip(): h,r=l.split(' :',1);T.append((h[0],[list(map(int,x.split())) for x in r.split('|')[1:]]))
    st=lv=0;gap=Counter();run=0;far=[];ins=0;big=0;nl=ln=0;dp=Counter();fz=[]
    for (o,x),(p,y) in zip(T,T[1:]):
        P,A=nests(x);Q,B=nests(y);n=len(P)+1
        if n>=20:
            ln+=1;c=[z for z in B if z[0]>=4]
            if c: nl+=1;dp[c[-1][1]]+=1
        if p=='i': gap[run]+=1;run=0;lv+=1
        else:
            run+=1;st+=1
            if n>=20: D=[l for l in P if P[l]!=Q[l]];far.append(max(D)/n);big+=1;ins+=any(z in B and max(D)<z[0] for z in A)
    print(L[0].split(':')[0][6:],f'| {st} 3-steps, {lv} leaves | 3-steps before a leaf {dict(sorted(gap.items()))} | longest bracket touched / n: mean {sum(far)/max(1,len(far)):.2f} | lines with a nest {nl}/{ln}, depths {dict(sorted(dp.items()))} | 3-steps inside a nest {ins}/{big}')
