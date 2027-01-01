"""Referee A: Lemma 1 (one pile) written from the text alone. usage: python3 -I lemma1_A.py
F = c*s*DEL with DEL a power of two; text: c = 2^56, DEL = 2^64. We look for the least c=2^f that still works."""
import random,sys
sys.setrecursionlimit(10**6)
class Fail(Exception): pass
def heights(ch,order):
    h=[0]*len(ch)
    for v in reversed(order):
        for c in ch[v]: h[v]=max(h[v],h[c]+1)
    return h
def label(ch,rng,f=56,delta=64,tries=2000):
    s=len(ch); order=[0]
    for v in order: order+=ch[v]
    par=[-1]*s
    for v in order:
        for c in ch[v]: par[c]=v
    h=heights(ch,order); DEL=1<<delta; F=(s<<f)*DEL; lab={0:0}; odd={}
    stat=[0,0]
    def okfree(vals):
        o=[]
        for x in vals:
            if x<=0: raise AssertionError("nonpositive form")
            y=x>>((x&-x).bit_length()-1)
            if y in odd or y in o: return False
            o.append(y)
        for y in o: odd[y]=1
        return True
    def choose(lo,hi,step,forms,cong=None):
        """parameter strictly inside (lo,hi), multiple of step (or = cong mod 2 step)"""
        a=lo//step+1; b=-(-hi//step)-1
        if b<a: raise Fail("empty window")
        for t in range(tries):
            x=rng.randint(a,b)*step
            if cong is not None and (x-cong)%(2*step): x+=step
            if not lo<x<hi: continue
            if okfree(forms(x)):
                stat[0]=max(stat[0],t+1); return x
        raise Fail("no choice")
    marked=[False]*s; maxb=[0]
    def forest(v):                       # children of v that are not marked, downwards
        st=[(v,1)]
        while st:
            w,b=st.pop(); c=[x for x in ch[w] if not marked[x]]; rng.shuffle(c); H=lab[w]; maxb[0]=max(maxb[0],b if c else 0)
            if c and (b>delta): raise Fail("denominator")
            if len(c)%2: x=c.pop(); assert H%2==0; lab[x]=H//2; st.append((x,b+1))
            for x,y in zip(c[::2],c[1::2]):
                z=choose(H//3,-(-2*H//3),DEL>>b,lambda t:(t,H-t)); lab[x]=z; lab[y]=H-z; st+=[(x,b+1),(y,b+1)]
    marked[0]=True
    for c in ch[0]: marked[c]=True
    if h[0]<17:
        for c in ch[0]: lab[c]=choose(2*F,3*F,DEL,lambda t:(t,))
        for c in ch[0]: forest(c)
    else:
        a=[0]
        for _ in range(3): a.append(max(ch[a[-1]],key=lambda c:h[c])); marked[a[-1]]=True
        a1,a2,a3=a[1:]; paths=[]
        def grow(c):
            P=[c]
            while len(P)<14:
                C=[x for x in ch[P[-1]] if h[x]>=13-len(P)]; P.append(rng.choice(C))
            for x in P: marked[x]=True
            paths.append(P)
        first=max((c for c in ch[a3]),key=lambda c:h[c]); grow(first)
        cand=[v for v in order if not marked[v] and marked[par[v]] and h[v]>=13]
        while cand:
            i=rng.randrange(len(cand)); c=cand[i]; cand[i]=cand[-1]; cand.pop()
            grow(c)
            for x in paths[-1]: cand+=[y for y in ch[x] if not marked[y] and h[y]>=13]
        while len(paths)%3!=1:
            for x in paths.pop(): marked[x]=False
        l=len(paths); sub=[0]*s
        for v in reversed(order):
            sub[v]=1+sum(sub[c] for c in ch[v] if not marked[c])
        wt=lambda P:sum(sub[v] for v in P)
        ws=sorted(paths,key=wt); tot=0
        for i,P in enumerate(ws,1): tot+=wt(P); assert tot*l<=s*i
        H={}; debt={}
        H0=10**4*F; lab[a1]=H0; okfree((H0,))
        x1=choose(2*F,3*F,DEL,lambda t:(t,H0-t,H0-2*t)); lab[a2]=x1; lab[a3]=H0-x1; H[1]=H0-2*x1; debt[a2]=x1
        for i in range(1,l+1):
            P=ws[i-1]; hh=H[i]; lab[P[7]]=hh; assert hh*1>=9970*F
            if i<=(l-1)//3:
                G=i*F//l
                for m,j in enumerate((3*i-1,3*i,3*i+1)):
                    x=choose(2*G,3*G,DEL,lambda t:(t,hh-t,hh-2*t)); u,w=P[8+2*m],P[9+2*m]
                    lab[u]=x; lab[w]=hh-x; H[j]=hh-2*x; debt[u]=x; hh-=x; forest(u)
            else:
                for m in range(2):
                    x=choose(2*F,3*F,DEL,lambda t:(t,hh-t,hh-2*t))
                    for q,y in zip(P[8+3*m:11+3*m],(x,hh-x,hh-2*x)): lab[q]=y
                    hh-=2*x
        for c in ch[0]:
            if c!=a1: lab[c]=choose(2*F,3*F,DEL,lambda t:(t,))      # text is silent here
        left=dict(debt); asg={}
        for P in paths[1:]+paths[:1]:
            st=par[P[0]]; k=[u for u in left if u!=st]; assert k; u=rng.choice(k); asg[P[0]]=left.pop(u)
        for P in paths:
            p=lab[par[P[0]]]; d=asg[P[0]]; HH=lab[P[7]]; e=1 if p<=5000*F else -1
            fm=lambda v:(v,v+d,p+e*(v+d),p+e*(2*v+d),p+e*(3*v+2*d),(HH+p+e*(3*v+2*d))//2,(HH-p-e*(3*v+2*d))//2)
            cong=(HH-p-e*2*d)%(2*DEL)                                # 3v=v mod 2DEL
            v=choose(1000*F,1100*F,DEL,fm,cong); f7=fm(v); v,t,A,B,x,h1,h2=f7
            assert 1600*F<x<8400*F<HH and min(f7)>F*0.5
            for q,y in zip(P[:7],((A,B,v,t,x) if e==1 else (t,v,A,B,x))+(h1,h2)): lab[q]=y
        for v in order:
            if v and marked[v] and v not in debt: forest(v)
            elif v in debt and (v==a2 or ws.index(next(P for P in ws if v in P))>=(l-1)//3): forest(v)
    vals=[lab[v] for v in order[1:]]; assert len(lab)==s and len(set(vals))==s-1 and 0 not in vals
    assert sorted(vals)==sorted(abs(lab[v]-lab[par[v]]) for v in order[1:]); assert max(vals)<=10**4*F
    return lab,stat[0],maxb[0]
def tree(kind,n,rng):
    ch=[[] for _ in range(n)]
    for v in range(1,n):
        if kind=='path': p=v-1
        elif kind=='star': p=0
        elif kind=='random': p=rng.randrange(v)
        elif kind=='long': p=rng.randrange(max(0,v-4),v)
        elif kind=='binary': p=(v-1)//2
        elif kind=='spider20': p=0 if v<=max(1,n//20) else v-max(1,n//20)
        elif kind=='comb40': p=v-1 if v%40 else v-40          # teeth of 39 on a spine
        elif kind=='broom': p=v-1 if v<n//2 else n//2-1
        elif kind=='cat': p=v-2+(v%2) if v>1 else 0
        elif kind=='bundle14': p=(0 if v<=30 else (v-1 if (v-31)%14 else rng.randrange(v-30,v) if v<60 else rng.choice([30,29,28])))
        ch[p].append(v)
    return ch
if __name__=='__main__':
    kinds=('path','star','random','long','binary','spider20','comb40','broom','cat','bundle14')
    cnt=0; worst=0; mb=0
    for k in kinds:
        for n in (2,3,5,16,17,18,19,20,32,33,46,60,61,75,200,1000):
            rng=random.Random(n); lab,t,b=label(tree(k,n,rng),rng); cnt+=1; worst=max(worst,t); mb=max(mb,b)
    print("true constants:",cnt,"rooted trees, all correct; most tries for one choice",worst,"; deepest short forest",mb)
    for k in kinds:
        r=[]
        for n in (20,75,200,1000,3000):
            best=None
            for d in range(1,44):                      # f = 0: F = s*DEL, DEL = 2^d; text: F = s*2^56*2^64
                try:
                    for seed in range(3):
                        rng=random.Random(seed); label(tree(k,n,rng),rng,f=0,delta=d,tries=400)
                    best=d; break
                except Fail: pass
            r.append((n,best))
        print(k,"(nodes, least e such that F = s*2^e works three times; text 120):",r)
