"""sec5.py: the class of section 5, own code. A rooted tree is a nested tuple of child subtrees.
  sec5.py all N    every rooted tree on n <= N nodes: membership read straight from (1)-(4); recipe run on members and, to see whether the
                   conditions are needed, a full search of the two-stack machine on every rooted tree
  sec5.py rand H K SEED CAP   K random members of depth H
The recipe is written from the text; the machine is told only which node to hang on which stack, labels are read off at the end and
everything is checked again from the labels: closed at every step, graceful at every closed-up stage, shape, v on 0."""
import sys, random
from functools import lru_cache
sys.setrecursionlimit(100000)
@lru_cache(None)
def forests(n,mx):              # multisets of rooted trees with n nodes in all, trees indexed (size,i) not above mx
    if n==0: return ((),)
    out=[]
    for s in range(min(n,mx[0]),0,-1):
        T=rooted(s)
        for i in range(len(T)-1,-1,-1):
            if (s,i)<=mx: out+=[(T[i],)+f for f in forests(n-s,(s,i))]
    return tuple(out)
@lru_cache(None)
def rooted(n): return tuple(forests(n-1,(n-1,10**9)))
def depth(t): return 0 if not t else 1+max(map(depth,t))
def member(t):
    h=depth(t)
    if h<2 or len(t)%2==0: return False
    def ok(s,d):
        if not s: return True
        nl=[c for c in s if c]
        if not nl: return d==h-1
        ev=sum(len(c)%2==0 for c in nl)
        return len(nl)%2==1 and ev<len(nl) and len(s)-len(nl)==ev and all(ok(c,d+1) for c in nl)
    return ok(t,0)
def flat(t):
    ch=[[]]; st=[(t,0)]
    while st:
        s,i=st.pop()
        for c in s: ch.append([]); ch[i].append(len(ch)-1); st.append((c,len(ch)-1))
    return ch
def recipe(ch):
    par={c:p for p in range(len(ch)) for c in ch[p]}; k=lambda w:1-len(ch[w])%2
    lst=[0]; skip={}; i=0; spare={p:[c for c in ch[p] if not ch[c]] for p in range(len(ch))}
    while i<len(lst):           # list of non-leaf nodes, parent by parent, even ones placed as the text says
        p=lst[i]; i+=1; nl=[c for c in ch[p] if ch[c]]
        if not nl: continue
        ev=[c for c in nl if k(c)]; od=[c for c in nl if not k(c)]; E=len(ev); m=len(nl)
        assert (E+k(p))%2==0; ne=(E+k(p))//2; no=E-ne; assert ne<=(m-1)//2 and 0<=no<=(m+1)//2
        for j in range(1,m+1):
            if j%2==0: lst.append(ev.pop() if ne and (ne:=ne-1)>=0 else od.pop())
            else: lst.append(ev.pop() if no and (no:=no-1)>=0 else od.pop())
        assert not ev and not od
    side={t:j%2 for j,t in enumerate(lst)}; queue={}   # queue[p]=(for L, for H) children of p in planned order
    q={p:([],[]) for p in lst}
    for j,t in enumerate(lst):
        if j and True:
            q[par[t]][side[t]].append(t)
        if k(t):
            p=par[t]; q[p][1-side[t]].append(spare[p].pop())
    last={p for p in lst if not any(ch[c] for c in ch[p])}
    S=[[0],[]]; f=[0,-1]; edges=[]
    for t in lst:
        s=side[t]; assert S[s][f[s]]==t, "finger not on the planned node"
        c=len(ch[t]); K=k(t); fw=(c+K+1)//2; bk=(c-K-1)//2
        if t in last:
            lv=spare[t]; opp=lv[:fw]; own=lv[fw:]
        else: opp,own=q[t][1-s],q[t][s]; assert not spare[t]
        assert len(opp)==fw and len(own)==bk
        for x in opp: S[1-s].append(x); edges.append((t,x)); f[1-s]+=1
        for x in own: S[s].append(x); edges.append((t,x)); f[1-s]-=1
    n=len(ch); lab={x:i for i,x in enumerate(S[0])}; lab.update({x:n-1-i for i,x in enumerate(S[1])})
    return [(lab[a],lab[b]) for a,b in edges],lab
def check(ch,e,lab,full):
    m=len(ch)-1; assert lab[0]==0 and sorted(lab.values())==list(range(m+1)) and len(e)==m
    assert sorted(tuple(sorted((lab[p],lab[c]))) for p in range(m+1) for c in ch[p])==sorted(tuple(sorted(x)) for x in e)
    placed={0}; p,P,q,Q=1,m,1,m; done=[]
    for j,(u,w) in enumerate(e):
        assert u in placed and w in (p,P) and abs(u-w) in (q,Q); l=abs(u-w)
        placed.add(w); p,P=(p+1,P) if w==p else (p,P-1); q,Q=(q+1,Q) if l==q else (q,Q-1); done.append((u,w))
        if full: 
            r=P-p+1; z=lambda x:x-r if x>P else x
            assert sorted(abs(z(a)-z(b)) for a,b in done)==list(range(1,j+2))
def machine(t):                 # full search: can the machine build t? state: shapes on stack positions; plain recursion with memo
    n=[0]
    def size(s): return 1+sum(map(size,s))
    N=size(t); seen=set()
    def go(L,H,a,b,left):
        if left==0: return True
        key=(L,H,a,b)
        if key in seen: return False
        seen.add(key)
        for s in (0,1):
            S,O,i=(L,H,a) if s==0 else (H,L,b)
            if not 0<=i<len(S): continue
            r=S[i]
            for j in range(len(r)):
                if j and r[j]==r[j-1]: continue
                S2=S[:i]+(r[:j]+r[j+1:],)+S[i+1:]; c=r[j]
                for fwd in (1,0):
                    S3,O3=(S2,O+(c,)) if fwd else (S2+(c,),O); d=1 if fwd else -1
                    if (go(S3,O3,a,b+d,left-1) if s==0 else go(O3,S3,a+d,b,left-1)): return True
        return False
    return go((t,),(),0,-1,N-1)
def rnd(h,rng,cap):
    odd=lambda hi:rng.randrange(1,hi+1,2)
    def sub(d,par):              # par: parity wanted for the number of children (1 odd, 0 even); height d
        if d==1: return ((),)*(odd(5) if par else 2*rng.randint(1,3))
        while 1:
            m=odd(cap); E=rng.randint(0,m-1)
            if E%2!=par: return tuple([sub(d-1,0) for _ in range(E)]+[sub(d-1,1) for _ in range(m-E)]+[()]*E)
            if m==1 and not par: continue
    return sub(h,1)
if __name__=="__main__":
    if sys.argv[1]=="all":
        for n in range(3,int(sys.argv[2])+1):
            c=[0]*4
            for t in rooted(n):
                M=member(t); c[0]+=1; c[1]+=M
                if M: ch=flat(t); e,lab=recipe(ch); check(ch,e,lab,True)
                if n<=11: B=machine(t); c[2]+=B; assert B or not M
            print("n=%d rooted trees %d, in the class %d (recipe right on all), machine builds %s"%(n,c[0],c[1],c[2] if n<=11 else "-"),flush=True)
    else:
        h,K,sd,cap=map(int,sys.argv[2:]); rng=random.Random(sd); big=0;multi=0
        for _ in range(K):
            t=rnd(h,rng,cap); assert member(t); ch=flat(t); e,lab=recipe(ch); big=max(big,len(ch)); check(ch,e,lab,len(ch)<400)
        print("h=%d: %d random members, largest %d nodes, all right"%(h,K,big))
