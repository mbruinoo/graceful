# small.py DIR NMAX : items 1, 2, 5 on every rooted tree (T, v) with at most NMAX nodes, against the tables of lines.cpp in DIR/tN.
# My own trees, own reading of the rule.  A tree is a parent list; v = node 0.
import sys; from collections import Counter,defaultdict
D,NM=sys.argv[1],int(sys.argv[2])
def forests(m,mx,F,memo={}):
    if m==0: return [()]
    if (m,mx) in memo: return memo[m,mx]
    r=[]
    for s in range(min(m,mx),0,-1):
        for i,t in enumerate(F[s]):
            for rest in forests(m-s,s,F): 
                if not rest or len(rest[0])<len(t) or (len(rest[0])==len(t) and rest[0]>=t): r.append((t,)+rest)
    memo[m,mx]=r; return r
F={}
for n in range(1,NM+1): F[n]=[]; F[n]=['('+''.join(sorted(x))+')' for x in forests(n-1,n-1,F)]
def parse(s):
    st=[];P=[]
    for c in s:
        if c=='(': P.append(st[-1] if st else -1); st.append(len(P)-1)
        else: st.pop()
    return P
def code(P,mark=-1):
    K=defaultdict(list)
    for i in range(len(P)-1,-1,-1):
        s=('[' if i==mark else '(')+''.join(sorted(K[i]))+(']' if i==mark else ')')
        if i: K[P[i]].append(s)
    return s
bad=Counter(); C=Counter(); least={}; ex={}
def fail(k,t): bad[k]+=1; ex.setdefault(k,t)
for n in range(4,NM+1):
    T={};Y={}
    for l in open('%s/t%d'%(D,n)):
        a=l.split()
        if a[0]=='T': T[a[1]]=(int(a[2]),int(a[3]))
        else: Y[a[1]]=int(a[2])
    assert len(set(F[n]))==len(F[n])
    for t in F[n]:
        if t not in T: fail('v cannot be on 0, deg v %s'%('>=3' if parse(t).count(0)>=3 else '<3'),t)
        P=parse(t); ch=Counter(P[1:]); dv=ch[0]
        off=[y for y in range(1,n) if ch[y]==0 and P[y]!=0]
        if not off: assert dv==n-1; continue                        # T is the star at v
        inner=[y for y in off if ch[P[y]]>1]; take=inner or off
        for y in take:                                              # item 1: structure, every choice the rule allows, every degree of v
            Q=[x-(x>y) for i,x in enumerate(P) if i!=y]; c2=Counter(Q[1:]); C['steps',n]+=1
            if c2[0]!=dv: fail('degree of v changed',t)
            lv=Counter(Q[i] for i in range(1,n-1) if c2[i]==0 and Q[i]!=0)
            if not inner and max(lv.values(),default=0)>1: fail('two leaves on a node after a tip step',t)
            if inner and c2[P[y]-(P[y]>y)]==0: fail('p became a leaf after an inner step',t)
        if dv<3: 
            if not inner: C['legs-only deg v=%d'%dv]+=1; (any(Y.get(code(P,y)) for y in off)) or fail('B at deg v = %d'%dv,t)
            continue
        C['trees deg>=3',n]+=1; C['throat',n]+=T.get(t,(0,0))[1]>0
        if n in T and not T[t][1]: ex.setdefault('no throat line',t)
        if not T.get(t,(0,0))[1]: ex.setdefault('no throat line, deg v>=3',t)
        for y in {code(P,y):y for y in off}.values():              # one y of each kind
            k='R' if ch[P[y]]>1 else 'tip'; C[k+' cases, T prime on %d'%(n-1)]+=1; q=Y.get(code(P,y),0)
            if not q: fail('%s, T prime on %d nodes'%(k,n-1),code(P,y))
        for y in take:
            q=Y.get(code(P,y),0); key=('order inner' if inner else 'order tip',dv==3,n)
            least[key]=min(least.get(key,10**9),q)
            if not q: fail('legs-first step without line',code(P,y))
        tips=[y for y in off if ch[P[y]]==1] or off
        if any(not Y.get(code(P,y),0) for y in tips): fail('tips last (some tip taken off first), n=%d'%n,t)
for d in (C,bad): 
    for k in sorted(d,key=str): print('HIT ' if d is bad else 'count',k,d[k],ex.get(k,'') if d is bad else '')
print({k:v for k,v in ex.items() if 'throat' in k}); print('least counts (kind, deg v = 3, nodes of T):'); 
for k in sorted(least,key=str): print(k,least[k])
