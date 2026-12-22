# skel.py SIZE SEC ROUNDS PER [CODE..] : R for all leaf numbers, skeleton by skeleton (skeleton = nodes of T' that are not leaves; v outermost, p = [ ]).
# A line of T gives a cone: start = its leaf numbers, directions = clean sets of one leaf (+1), of two leaves of one node (+2), of one leaf on each of two nodes (+1,+1).
# Certificates (lines as slots) are kept in cert/s<SIZE>.txt.  Coverage is shown on a grid first and then by z3 for ALL leaf numbers.
import sys,os,re,time,itertools,subprocess,numpy as np
from collections import defaultdict
def rooted(n):
    if n==1: return ['()']
    out=set()
    def parts(n,mx):
        if n==0: yield []; return
        for k in range(min(n,mx),0,-1):
            for r in parts(n-k,k): yield [k]+r
    for P in parts(n-1,n-1):
        for q in itertools.product(*[rooted(k) for k in P]): out.add('('+''.join(sorted(q))+')')
    return sorted(out)
def tree(s):
    K=[];st=[];p=None
    for c in s:
        if c in '([':
            K.append([]);u=len(K)-1
            if st:K[st[-1]].append(u)
            if c=='[':p=u
            st.append(u)
        elif c in ')]': st.pop()
    return K,p
def canon(K,p,u=0): return ('[' if u==p else '(')+''.join(sorted(canon(K,p,c) for c in K[u]))+(']' if u==p else ')')
def skeletons(n):
    S=set()
    for t in rooted(n):
        K,_=tree(t)
        for p in range(1,n): S.add(canon(K,p))
    return sorted(S)
def autos(K,p):   # permutations of the nodes keeping the tree, v and p
    def iso(a,b):
        if (a==p)!=(b==p) or len(K[a])!=len(K[b]): return
        if not K[a]: yield {a:b}; return
        for pr in itertools.permutations(K[b]):
            for ms in itertools.product(*[list(iso(x,y)) for x,y in zip(K[a],pr)]):
                d={a:b}
                for m in ms: d.update(m)
                yield d
    return list(iso(0,0))
def mins(K,p): return [max(0,3-len(K[0])) if u==0 else (0 if K[u] else 1) for u in range(len(K))]
def cone(K,p,line):
    """line 'x0:l,l x1:.. y' -> (leaf numbers, set of clean directions), everything recomputed from the slots, or raises"""
    w=line.split(); y=int(w[-1]); x=[];L=[]
    for a in w[:-1]:
        h,t=a.split(':'); x.append(int(h)); L.append([int(q) for q in t.split(',')] if t else [])
    n=len(K); assert len(x)==n and x[0]==0
    E=[(x[u],x[c]) for u in range(n) for c in K[u]]+[(x[u],q) for u in range(n) for q in L[u]]+[(x[p],y)]
    N=len(E); assert sorted(x+[q for l in L for q in l]+[y])==list(range(N+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,N+1))
    B=[None]*(N+1)
    for a,b in E: B[abs(a-b)]=(min(a,b),max(a,b))
    def clean(D): return all(sum(B[l][0]<q<B[l][1] for q,_ in D)==sum(e<l for _,e in D) for l in range(1,N+1))
    assert clean([(y,abs(y-x[p]))])
    # D is clean when, for every length l: number of D under arc l = number of D's arcs shorter than l.  (That difference, +1) is one base-8 digit for each l.
    A=[(sum(((B[l][0]<q<B[l][1])-(abs(q-x[u])<l)+1)<<3*l for l in range(1,N+1)),u) for u in range(1,n) if u!=p for q in L[u]]; one=sum(1<<3*l for l in range(1,N+1)); V={(u,) for t,u in A if t==one}; at={}
    for t,u in A:
        for w in at.get(2*one-t,()): V.add((min(u,w),max(u,w)))
        at.setdefault(t,set()).add(u)
    return tuple(len(l) for l in L),frozenset(V)
def cones(K,p,a,V,free):
    """simple cones: every free node has step 1, 2 or none (9); some disjoint mixed pairs"""
    c={u:(1 if (u,) in V else 2 if (u,u) in V else 9) for u in free}
    M=[d for d in V if len(d)==2 and d[0]!=d[1] and not (c[d[0]]==1 and c[d[1]]==1)]
    out=[]
    def rec(i,ch,us):
        if i==len(M):
            if all(d in ch or d[0] in us or d[1] in us for d in M): out.append(tuple(ch))
            return
        rec(i+1,ch,us)
        if M[i][0] not in us and M[i][1] not in us: rec(i+1,ch+[M[i]],us|set(M[i]))
    rec(0,[],set())
    return [(a,c,m) for m in out]
def member(C,X,land,lor):
    """conditions for X (dict node -> value) to lie in the cone; works for numpy grids and for z3 terms"""
    a,c,m=C; r=[]; inm={u for d in m for u in d}
    for u in X:
        d=X[u]-a[u]
        if u in inm: continue
        r.append(d==0 if c[u]==9 else d>=0)
        if c[u]==2: r.append(d%2==0)
    for i,j in m:
        if c[i]>c[j]: i,j=j,i
        d,e=X[i]-a[i],X[j]-a[j]; r+= [d>=0,e>=0]
        if (c[i],c[j])==(1,2): r.append(lor(e%2==0,d>=1))
        if (c[i],c[j])==(1,9): r.append(d>=e)
        if (c[i],c[j])==(2,2): r.append((d-e)%2==0)
        if (c[i],c[j])==(2,9): r+=[d>=e,(d-e)%2==0]
        if (c[i],c[j])==(9,9): r.append(d==e)
    return r
class Sk:
    def __init__(s,code):
        s.code=code; s.K,s.p=tree(code); s.mn=mins(s.K,s.p); s.free=[u for u in range(1,len(s.K)) if u!=s.p]; s.A=autos(s.K,s.p); s.C={}; s.done=False; s.G=None; s.top=None
    def add(s,line):
        a,V=cone(s.K,s.p,line)
        if a[0]!=s.mn[0] or a[s.p]!=s.mn[s.p]: return
        for f in s.A:
            b=[0]*len(a)
            for u in f: b[f[u]]=a[u]
            W={tuple(sorted(f[u] for u in d)) for d in V}
            for C in cones(s.K,s.p,tuple(b),W,s.free): s.C.setdefault((C[0],tuple(sorted(C[1].items())),C[2]),(C,line))
    def holes(s):
        d=len(s.free)
        if d==0: return [] if s.C else [()]
        ma=max([max(C[0][u] for u in s.free) for C,_ in s.C.values()] or [1]); top=max(8,min(ma+4,{1:40,2:30,3:20,4:13,5:9}.get(d,8)))
        if s.top!=top: s.top=top; s.G=None
        ax=[np.arange(s.mn[u],top+1).reshape([-1 if i==j else 1 for j in range(d)]) for i,u in enumerate(s.free)]; X=dict(zip(s.free,ax)); sh=tuple(top+1-s.mn[u] for u in s.free)
        if s.G is None: s.G=np.zeros(sh,bool); s.seen=set()
        for k,(C,_) in s.C.items():
            if k in s.seen: continue
            s.seen.add(k); g=np.ones(sh,bool)
            for t in member(C,X,None,np.logical_or): g=g&t
            s.G|=g
        return [tuple(int(q)+s.mn[u] for q,u in zip(r,s.free)) for r in np.argwhere(~s.G)]
    def prove(s,ms=60000):
        import z3
        if not s.free: return bool(s.C) or None
        X={u:z3.Int(f'x{u}') for u in s.free}; Z=z3.Solver(); Z.set('timeout',ms)
        for u in s.free: Z.add(X[u]>=s.mn[u])
        for C,_ in s.C.values(): Z.add(z3.Not(z3.And(*member(C,X,z3.And,z3.Or))))
        r=Z.check()
        if r==z3.unsat: return True
        if r==z3.unknown: return None
        m=Z.model(); return tuple(m[X[u]].as_long() for u in s.free)
    def put(s,q):
        v=list(s.mn)
        for u,x in zip(s.free,q): v[u]=x
        i=iter(v); return ''.join(c+(str(next(i)) if c in '([' else '') for c in s.code)
def load(size):
    D={}
    f=f'src/ready/cert/s{size}.txt'
    if os.path.exists(f):
        for l in open(f):
            if '|' in l: c,x=l.rstrip().split(' |'); D.setdefault(re.sub(r'\d','',c),[]).append((c,x))
    return D
if __name__=='__main__':
    size=int(sys.argv[1]);sec=float(sys.argv[2]);rounds=int(sys.argv[3]);per=int(sys.argv[4]);only=sys.argv[5:]; T0=time.time(); TL=float(os.environ.get('TL','90'))
    os.makedirs('src/ready/out',exist_ok=True); W=f'src/ready/out/skel{size}.txt'   # all lines seen
    S={c:Sk(c) for c in (only or skeletons(size))}
    if os.path.exists(W):
        for l in open(W):
            c,x=l.rstrip().split(' |'); k=re.sub(r'\d','',c)
            if k in S: S[k].add(x)
    print('skeletons',len(S))
    for r in range(rounds):
        ask=[]; op=0; tot=0
        for c,s in S.items():
            if s.done: continue
            h=s.holes()
            if not h:
                q=s.prove(20000)
                if q is True: s.done=True; continue
                if q is None: print('z3 undecided',c); continue
                h=[q]
            op+=1; tot+=len(h); h.sort(key=lambda q:(sum(q),q)); pick=[]; seen=set()
            for q in h:
                k=tuple(x%2 for x in q)
                if k not in seen: seen.add(k); pick.append(q)
            pick=pick[:per]; far=[q for q in h[len(h)//2:]][:max(0,per-len(pick))]
            ask+=[s.put(q) for q in pick+far]
        print('round',r,'open',op,'holes',tot,'asked',len(ask),'largest',max([sum(map(int,re.findall(r'\d+',a)))+size for a in ask] or [0]),'nodes; time %.0f'%(time.time()-T0),flush=True)
        if not ask or time.time()-T0+len(ask)*sec/4>TL: break
        o=subprocess.run(['src/ready/out/gline',str(sec),str(int(time.time())%99991)],input='\n'.join(ask),capture_output=True,text=True).stdout
        with open(W,'a') as f: f.write(o)
        for l in o.splitlines():
            c,x=l.split(' |'); S[re.sub(r'\d','',c)].add(x)
    print('size',size,'settled',sum(s.done for s in S.values()),'of',len(S),'open',[c for c,s in S.items() if not s.done][:12])
