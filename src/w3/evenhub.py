# evenhub.py SEED COUNT : builds the line of the big-hub lemma (WRITEUP) for random trees with v next to the hub p and v even, and checks it.
# Prints a table: nodes besides the k leaves of p, k used, how many leaves of p come off alone.  With SHOW=1 one small line.
import sys,random,os; from fractions import Fraction
sys.setrecursionlimit(10000)
def even(ch,u,memo):
    if u not in memo: e=[even(ch,c,memo) for c in ch[u]]; memo[u]=len(e)%2==0 and 2*sum(e)>=len(e)
    return memo[u]
def gap(f,b):            # a free slot above every small node and below every big one
    a=max(x for u,x in f.items() if u not in b); return min(f[u] for u in b)-a>1
def build(ch,v,p,R,span):     # ch: children lists, tree rooted at p; v a child of p.  returns slots (p on 0, v on N) of all nodes but the leaves of p that fill up
    memo={}; assert even(ch,v,memo); D=2**6; f={p:0}; small={}; 
    for t in range(4000):
        f={p:0}; N=span; bad=False; used=set(); bigs=[]
        def put(u,x):
            nonlocal bad
            if x in used or x<=0 or x!=int(x): bad=True
            used.add(x); f[u]=x
        def below(u):          # u small: anything goes
            F=f[u]; c=list(ch[u]); R.shuffle(c)
            if len(c)%2:
                w=c.pop(); 
                if F%2: return fail()
                put(w,F//2); below(w)
            for a,b in zip(c[::2],c[1::2]):
                if F<3: return fail()
                x=pick(F-1); put(a,x); put(b,F-x)
                if bad: return
                below(a); below(b)
        def fail():
            nonlocal bad
            bad=True
        def pick(m): j=R.choice([1,1,2,2,4,8]); return max(1,R.randint(1,max(1,m//j))*j) if j<=m else 1
        def big(u):            # u big and even: one of each pair small, the other big and even
            bigs.append(u); F=f[u]; e=[c for c in ch[u] if even(ch,c,memo)]; o=[c for c in ch[u] if not even(ch,c,memo)]; R.shuffle(e)
            P=list(zip(o,e))+list(zip(e[len(o)::2],e[len(o)+1::2]))      # (small, big and even)
            for x,z in P:
                a=pick(span//2-1-0) if span<40 else pick(span//3); put(x,a); put(z,F-a)
                if bad: return
                below(x); big(z)
        put(v,N); big(v)
        for c in ch[p]:
            if c!=v and ch[c] and not bad: put(c,pick(span//3)); below(c)
        if not bad and len(set(f.values()))==len(f) and len(f)==1+sum(map(len,ch)) and gap(f,set(bigs)): 
            return f
    return None
def rnd(R,m):
    ch=[[] for _ in range(m)]
    for i in range(2,m): ch[0 if R.random()<.15 else R.randrange(1,i)].append(i)
    ch[0].append(1); return ch    # p=0, v=1
if __name__=='__main__':
    R=random.Random(sys.argv[1]); done=bad=none=0; G=[]
    while done<int(sys.argv[2]):
        m=R.randint(4,16); ch=rnd(R,m)
        if not even(ch,1,{}) or len(ch[1])<2: continue
        for c in list(ch[0]):
            if not ch[c]: ch[0].remove(c)       # leaves of p are the filling
        keep=[u for u in range(m) if u==0 or any(u in x for x in ch)]
        for span in (12,16,24,40,80,160,400,1500):
            f=build(ch,1,0,R,span)
            if f: break
        if not f: none+=1; done+=1; continue
        N=span; par={c:u for u in ch and range(m) for c in ch[u] if u in f and c in f}; E=[(f[par[c]],f[c]) for c in par]; free=[s for s in range(1,N+1) if s not in f.values()]; E+=[(0,s) for s in free]
        ok=sorted(abs(a-b) for a,b in E)==list(range(1,N+1)) and len(E)==N
        good=0
        for s in free:
            sh=lambda x:x-(x>s)
            if sorted(abs(sh(a)-sh(b)) for a,b in E if (a,b)!=(0,s))==list(range(1,N)): good+=1
        lo=max([x for x in f.values() if 2*x<N] or [0]); hi=min(x for x in f.values() if 2*x>N); done+=1
        if not ok: bad+=1; print('BAD',ch,f)
        G.append((len(keep),len(free),good))
        if os.getenv('SHOW') and done<4: print(ch,f,'free',free,'come off',good)
    print('trees',done,'lines wrong',bad,'no slots drawn',none,'no hub leaf comes off',sum(g==0 for _,_,g in G),'median k',sorted(k for _,k,_ in G)[len(G)//2])
