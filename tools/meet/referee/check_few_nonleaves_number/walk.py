"""Section 7: exact leaf counts.  Follows the proof of Lemma 6 for small mu and W; the allotment F per
donor and class is a parameter (the proof's 10^5 r^3 is only an upper bound for what the blocks use)."""
import random
from collections import Counter, defaultdict

def hall(es):
    """distinct tails x and distinct heads x+e modulo p+1"""
    m=len(es)+1; head={}; used=set()
    for e in es:
        e%=m; u,v=[h for h in range(m) if h not in used][:2]; tried=set()
        while True:
            x=(u-e)%m; assert x not in tried; tried.add(x)
            if x not in head: head[x]=u; used.add(u); break
            w=head[x]; head[x]=u; used.add(u); used.discard(w); u,v,e=v,w,(w-x)%m
    return head                                   # tail -> head

def block(opp_pairs,dir_singles,mu,W,r,use):
    """one block. 'op': L_i->H_{i-d}, H_j->L_{j+d}; 'di': L_i->L_{i-d}, H_j->H_{j+d}. Returns its number of depths."""
    p=len(opp_pairs); Lin=set(); Hin=set()
    if p:
        m=p+1; pool=defaultdict(list)
        for d in opp_pairs: pool[(-d)%m].append(d)
        for i,h in hall([-d for d in opp_pairs]).items():
            d=pool[(h-i)%m].pop()
            assert i not in Lin and i-d not in Hin and -W<=i-d<=p+W
            Lin.add(i); Hin.add(i-d); use['op',d]+=2
    lo,top=-W,p+W+1; ext=100*r*r*W; end=top+ext
    for d in dir_singles:
        a=abs(d); s=1 if d>0 else -1; f=a//r
        st=[s*x for x in [f+1]*(a-f*r)+[f]*(r-a+f*r) if x]
        cyc=[0,-d]
        for x in st[:-1]: cyc.append(cyc[-1]+x)
        assert cyc[-1]+st[-1]==0 and all(abs(x)<=mu for x in st)
        b=next(b for b in range(top-min(cyc),end-max(cyc)) if all(b+c not in Lin for c in cyc))
        Lin.update(b+c for c in cyc); use['di',d]+=1
        for x in st: use['di',-x]+=1
    for strip,sg in((Lin,1),(Hin,-1)):
        for a in range(lo,end,mu+1):
            hole=[x for x in range(a,min(a+mu+1,end)) if x not in strip]
            for x,y in zip(hole,reversed(hole)): use['di',sg*(x-y)]+=1
    return end-lo

def tour(A,B,mu):
    """closed walk with A[u] vertical steps in column u, B[v] horizontal steps in row v"""
    E=Counter(); R=range(-mu,mu+1); c={}          # ('v',u,y): (u,y)-(u,y+1); ('h',x,v): (x,v)-(x+1,v)
    for k,X in(('C',A),('R',B)):
        s=0
        for i in R: s+=X[i]; c[k,i]=s%2
        assert c.pop((k,mu))==0
    P=[(k,i) for i in range(-mu,mu) for k in 'CR']; sq=[]
    for a,b in zip(P,P[1:]):
        if c[a]: sq.append((a,b)); c[b]^=1
    assert c[P[-1]]==0
    for a,b in sq:
        i=a[1] if a[0]=='C' else b[1]; j=a[1] if a[0]=='R' else b[1]; assert i in(j,j+1)
        for e in(('v',i,j),('v',i+1,j),('h',i,j),('h',i,j+1)): E[e]+=1
    dv={-mu:('v',-mu,-mu)}; dh={mu:('h',mu-1,mu)}
    for i in range(-mu,mu): dh[i]=('h',i,i); dv[i+1]=('v',i+1,i)
    for e in list(dv.values())+list(dh.values()): E[e]+=2
    for X,k,pos,dd in((A,'v',1,dv),(B,'h',2,dh)):
        for u in R:
            a=sum(m for e,m in E.items() if e[0]==k and e[pos]==u)
            assert a<=6 and X[u]>=a and (X[u]-a)%2==0; E[dd[u]]+=X[u]-a
    adj=defaultdict(Counter)
    for (k,x,y),m in E.items():
        a=(x,y); b=(x,y+1) if k=='v' else (x+1,y); adj[a][b]+=m; adj[b][a]+=m
    st=[(0,0)]; out=[]
    while st:
        a=st[-1]; b=next((b for b,m in adj[a].items() if m),None)
        if b is None: out.append(st.pop())
        else: adj[a][b]-=1; adj[b][a]-=1; st.append(b)
    assert len(out)-1==sum(A.values())+sum(B.values())
    return out

def run(rng):
    mu=rng.randrange(1,4); W=rng.randrange(mu,3*mu+1); r=-(-W//mu)
    F=2*(110*r**3*2+3*r*r)+20                    # proof: 10^5 r^3
    low={};high={}
    for S in(low,high):
        for d in range(-W,W+1):
            S[d]=rng.randrange(10*F,12*F) if abs(d)<=mu else rng.choice([0,1,2,3,rng.randrange(40)])
    M=4*W+1+rng.randrange(8); tot=sum(low.values())+sum(high.values())
    while (tot+2*M-1)%4: low[0]+=1; tot+=1        # free labels M..Q-M with 4 | Q
    Q=tot+2*M-1
    offs=lambda: sum(d*c for S in(low,high) for d,c in S.items())
    s1=('hi',1) if offs()%2 else ('lo',0); assert (4+Q-Q//2-2 if s1[0]=='hi' else Q//2+2)==Q//2+2
    (high if s1[0]=='hi' else low)[s1[1]]-=1
    (high if sum(high.values())%2 else low)[0]-=1; low[0]-=1
    assert offs()%2==0 and sum(high.values())%2==0 and sum(low.values())%2==0
    classes=[[j for j in range(M,(Q+1)//2) if j%4==e and j!=Q//2-2] for e in range(4)]
    assert all(c==list(range(c[0],c[0]+4*len(c),4)) for c in classes)
    quota=[2*len(c) for c in classes]; assert max(quota)-min(quota)<=4
    give=[Counter() for _ in range(4)]; rest=Counter()
    for side,S in(('lo',low),('hi',high)):
        for d,c in S.items():
            if abs(d)<=mu:
                for g in give: g[side,d]+=F
                c-=4*F
            if c%2: give[0][side,d]+=1; c-=1
            rest[side,d]=c
    for g,qu in zip(give,quota):
        need=qu-sum(g.values()); assert need>=0 and need%2==0
        for k in rest:
            t=min(need,rest[k]); g[k]+=t; rest[k]-=t; need-=t
    assert not any(rest.values()); worst=0
    for g,cl in zip(give,classes):
        used=Counter(); tl=0
        for di,op in(('lo','hi'),('hi','lo')):
            hp=[d for (s,d),c in g.items() if s==op and abs(d)>mu for _ in range(c//2)]
            ls=[d for (s,d),c in g.items() if s==di and abs(d)>mu and c%2]
            use=Counter(); n=block(hp,ls,mu,W,r,use); tl+=n; assert sum(use.values())==2*n
            for (s,d),c in use.items(): used[di if s=='di' else op,d]+=c
        left=Counter(g); left.subtract(used)
        for (s,d),c in left.items(): assert (c==0) if abs(d)>mu else c>=10
        worst=max(worst,max(used[s,d] for s in('lo','hi') for d in range(-mu,mu+1)))
        w=tour({u:left['lo',u] for u in range(-mu,mu+1)},{v:left['hi',v] for v in range(-mu,mu+1)},mu)
        i=j=k=l=0; cnt=Counter(); si=set(); so=set()
        for (x,y),(x2,y2) in zip(w,w[1:]):
            assert (x,y)==(i-k,i-l)
            D=(x2-x,y2-y)
            if D==(0,1): a,b=('L',i),('L',k); i+=1;k+=1; cnt['lo',x]+=1
            elif D==(0,-1): a,b=('H',j),('H',l); assert l-j==x; j+=1;l+=1; cnt['lo',x]+=1
            elif D==(1,0): a,b=('L',i),('H',l); i+=1;l+=1; cnt['hi',y]+=1
            else: a,b=('H',j),('L',k); assert k-j==y; j+=1;k+=1; cnt['hi',y]+=1
            si.add(a); so.add(b)
        n=len(cl)-tl; assert i==j==k==l==n and len(si)==len(so)==2*n
        assert all(cnt[k_]==left[k_] for k_ in left)
    return r,worst
if __name__=='__main__':
    rng=random.Random(3); R=defaultdict(int)
    for _ in range(40):
        r,w=run(rng); R[r]=max(R[r],w)
    for r,w in R.items(): assert w<=223*r**3
    print("walk: 40 random leaf counts met exactly; most leaves of one donor used before the walk, by r:",dict(sorted(R.items())))
