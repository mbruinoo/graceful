# hang.py : own tests, from the definitions, of Lemma 3, Theorem 4, the S-rule, Lemma 5 and the worked lines of src/join/WRITEUP.md.   python3 hang.py
# A line = (slot list pos, parent list par).  Every result is re-tested by good().
import random,sys
from itertools import permutations
from functools import lru_cache
sys.setrecursionlimit(10000)
def good(pos,E): n=len(pos); return sorted(pos)==list(range(n)) and len(E)==n-1 and sorted(abs(pos[a]-pos[b]) for a,b in E)==list(range(1,n))
def conn(n,E):
    p=list(range(n))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in E: p[f(a)]=f(b)
    return len({f(i) for i in range(n)})==1
def throats(n,E): return [g for g in range(1,n) if all(min(e)<g<=max(e) for e in E)]
@lru_cache(None)
def lines(n):                                   # all graceful tree lines, nodes named by slot
    out=[]
    def r(l,E):
        if l==0:
            if conn(n,E): out.append(tuple(E))
            return
        for i in range(n-l): r(l-1,E+[(i,i+l)])
    r(n-1,[]); return out
def glue(nH,EH,g,q,nB,EB,b,flip):               # B (or its mirror image) into gap g of H, join q-b. nodes named by new slot
    m=lambda x:x+(x>=g)*nB; k=(lambda x:g+nB-1-x) if flip else (lambda x:g+x)
    return nH+nB,[(m(a),m(c)) for a,c in EH]+[(k(a),k(c)) for a,c in EB]+[(m(q),k(b))]
def lemma3():
    ok=wrong=conv=0; kept=keptbad=0
    for nH in range(1,7):
        for EH in lines(nH):
            for g in (throats(nH,EH) if nH>1 else [1]):
                for q in range(nH):
                    t=g-1-q if q<g else q-g
                    for nB in range(1,6):
                        for EB in lines(nB):
                            for b in range(nB):
                                behind=nB-1-b if q<g else b          # slots of B behind b, seen from q
                                n,E=glue(nH,EH,g,q,nB,EB,b,False); G=good(list(range(n)),E) and conn(n,E)
                                if behind==t: ok+=G; wrong+=not G
                                else: conv+=G
                                if behind==t:
                                    tb=throats(nB,EB) if nB>1 else []
                                    far=any((b>=h) if q<g else (b<h) for h in tb)
                                    if far: kept+=1; keptbad+=not throats(n,E)
    print('Lemma 3 exhaustive |H|<=6 |B|<=5: right depth ok',ok,'wrong',wrong,'; wrong depth but graceful',conv,'; throat kept',kept,'lost',keptbad)
class T:                                         # my own Theorem 4 state: left side list (v first), right side list, both in slot order
    def __init__(s,k): s.L=[0]; s.R=list(range(1,k+1)); s.E=[(0,i) for i in s.R]; s.n=k+1
    def cp(s): t=T(0); t.L,t.R,t.E,t.n=s.L[:],s.R[:],s.E[:],s.n; return t
    def dep(s,q): return len(s.L)-1-s.L.index(q) if q in s.L else s.R.index(q)
    def leaf(s): s.R.append(s.n); s.E.append((0,s.n)); s.n+=1
    def hang(s,q,l,rnd=None):
        t=s.dep(q); x,y=s.n,s.n+1; lv=list(range(s.n+2,s.n+2+l)); 
        if rnd: rnd.shuffle(lv)
        s.n+=l+2; s.E+=[(q,x),(x,y)]+[(y,z) for z in lv]; far=lv[:]
        if q in s.L: far.insert(l-t,x); s.L=s.L+[y]; s.R=far+s.R       # t slots to the right of x
        else: far.insert(t,x); s.R=[y]+s.R; s.L=s.L+far
        return x,y
    def ok(s):
        o=s.L+s.R; p=[0]*s.n
        for i,u in enumerate(o): p[u]=i
        g=len(s.L); return p[0]==0 and good(p,s.E) and conn(s.n,s.E) and all(min(p[a],p[b])<g<=max(p[a],p[b]) for a,b in s.E)
def thm4_all(N):
    c=[0,0]; seen=set()
    def r(s):
        k=(tuple(s.L),tuple(s.R),tuple(s.E))
        if k in seen: return
        seen.add(k); c[0]+=1; c[1]+=not s.ok()
        if s.n<N: u=s.cp(); u.leaf(); r(u)
        for q in range(s.n):
            for l in range(s.dep(q),N-s.n-1): u=s.cp(); u.hang(q,l); r(u)
    for k in range(5): r(T(k))
    print('Theorem 4, every build to',N,'nodes:',c[0],'lines, wrong',c[1])
def thm4_rnd(C,R):
    bad=h=0; sizes=[]
    for _ in range(C):
        s=T(R.randint(0,4)); N=R.randint(30,200)
        while s.n<N:
            if R.random()<.15: s.leaf(); continue
            c=[q for q in range(s.n) if s.dep(q)<=N//6+1]; q=R.choice(c); s.hang(q,s.dep(q)+R.choice([0,0,0,1,3]),R); h+=1
            if R.random()<.2: bad+=not s.ok()
        bad+=not s.ok(); sizes.append(s.n)
    print('Theorem 4, random:',C,'trees',min(sizes),'to',max(sizes),'nodes,',h,'hangings, wrong',bad)
def srule(C,R):
    bad=0; big=0
    for _ in range(C):
        k=R.randint(2,25); par=[None]+[R.randrange(max(0,i-6),i) for i in range(1,k)]    # S, labels = an order with parents first
        s=T(R.randint(0,3)); name=[0]
        for w in range(1,k):
            need=sum(1 for z in range(k) if par[w]<z<w); assert s.dep(name[par[w]])==need
            name.append(s.hang(name[par[w]],need+R.choice([0,0,1]),R)[1])
        bad+=not s.ok(); big=max(big,s.n)
    print('S-rule, random:',C,'trees, largest',big,'wrong',bad)
def zig(m,t):                                    # end on slot t of a path on m nodes, by hand where possible, else None (then search)
    if t>m-1-t:
        r=zig(m,m-1-t); return None if r is None else [m-1-x for x in r]
    N=m-1
    if m==2*t+1 or m==2*t+2:
        o=[t]
        for i in range(1,t+1): o+=[t+i,t-i]
        return o if m==2*t+1 else [N-x for x in [t+1]+[y for i in range(1,t+1) for y in (t+1-i,t+1+i)]+[0]]
    if m>=3*t+2:                                 # t,N-t+1,t-1,...,N,0 then a core of m-2t-1 nodes with t slots behind its first node
        c=m-2*t-1; r=zig(c,c-1-t)
        if r is None: return None
        o=[t]
        for i in range(1,t+1): o+=[N-t+i,t-i]
        return o+[t+1+x for x in r]
    return None
def ends(M):
    byhand=srch=bad=0; tab={}
    for m in range(1,M+1):
        for t in range(m):
            r=zig(m,t)
            if r is None:
                tab[m,t]=None; srch+=1; continue
            byhand+=1; bad+=not(r[0]==t and good(r,[(i,i+1) for i in range(m-1)]))
            tab[m,t]=r
    print('path ends to',M,'nodes: by the elementary rule',byhand,'wrong',bad,'left to the cited theorem',srch,'smallest',[k for k in tab if tab[k] is None][:4])
    return tab
def search(m,t):
    used=[0]*m; ul=[0]*m; o=[t]; used[t]=1
    def go():
        if len(o)==m: return True
        c=[s for s in range(m) if not used[s] and not ul[abs(s-o[-1])]]
        for s in sorted(c,key=lambda s:-abs(s-o[-1])):
            d=abs(s-o[-1]); used[s]=ul[d]=1; o.append(s)
            if go(): return True
            o.pop(); used[s]=ul[d]=0
        return False
    return o if go() else None
def leg(C,R,tab,cap):
    bad=no=0; big=0
    for _ in range(C):
        s=T(R.randint(0,4)); N=R.randint(10,180)
        while s.n<N: q=R.choice([q for q in range(s.n) if s.dep(q)<=14]); s.hang(q,s.dep(q)+R.choice([0,1,2]),R)
        q=R.choice([q for q in range(s.n) if s.dep(q)<=14]); t=s.dep(q); m=R.randint(t+1,3*t+20)
        w=tab.get((m,t)) or (search(m,t) if m<=cap else None)
        if not w: no+=1; continue
        o=s.L+[None]*m+s.R; p={u:i for i,u in enumerate(o) if u is not None}; g=len(s.L)
        for i,x in enumerate(w): p[s.n+i]=g+(m-1-x if q in s.L else x)
        E=s.E+[(q,s.n)]+[(s.n+i,s.n+i+1) for i in range(m-1)]
        P=[p[i] for i in range(s.n+m)]; bad+=not(good(P,E) and conn(len(P),E) and P[0]==0); big=max(big,len(P))
    print('Lemma 5, random:',C-no,'legs on trees to',big,'nodes, wrong',bad,'skipped (no path line at hand)',no)
def worked():
    S=['0-4 0-3 0-2 1-2','0-5 0-4 0-3 1-3 1-2','0-6 0-5 0-4 3-5 2-3 1-4','0-7 0-6 1-6 1-5 4-7 0-2 2-3','0-8 0-7 1-7 0-5 3-6 6-8 4-5 2-6','0-8 0-7 0-6 1-6 1-5 0-3 2-4 2-3','0-6 1-6 1-5 2-5 1-3 3-4','0-5 1-5 1-4 0-2 3-4','0-2 1-7 0-7 1-5 4-5 1-6 3-6']
    print('worked lines:',[good(list(range(len(z.split())+1)),[tuple(map(int,e.split('-'))) for e in z.split()]) for z in S])
if __name__=='__main__':
    R=random.Random(20261222); worked(); lemma3(); thm4_all(14); thm4_rnd(1500,R); srule(1500,R); tab=ends(200)
    miss=[(m,t) for (m,t),v in tab.items() if v is None and m<=22]; f=[k for k in miss if not search(*k)]; print('searched ends to 22 nodes:',len(miss),'not found',f)
    leg(2000,R,tab,22)
