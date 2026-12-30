# irreducible rooted trees when bundles may sit at one or two nodes.  python3 two.py k Q maxsize
import sys, time
k, Q, M = map(int, sys.argv[1:4])
B = 4
def pack(n, e): return sum(c << B*i for i, c in enumerate(list(n)+list(e)))
def unpack(x): v=[(x >> B*i) & 15 for i in range(2*k)]; return v[:k], v[k:]
P = 7
HI = sum(8 << B*i for i in range(2*k)); ADD = sum((7-P) << B*i for i in range(2*k))
TG = {p*k: pack([p]*k, [p]*k) for p in range(1, P+1)}
sets=[]; ids={}
def intern(S, size):
    key=(size, S)
    if key not in ids: ids[key]=len(sets); sets.append(key)
    return ids[key]
sumc={}
def sumset(A, Bs):
    return frozenset(z for a in A for b in Bs for z in (a+b,) if not (z+ADD) & HI)
def padd(i, j):   # join two bundles at the same node
    key=(i,j) if i<j else (j,i)
    if key not in sumc:
        (s,A),(t,C)=sets[i],sets[j]
        sumc[key]=intern(sumset(A,C), s+t) if s+t<=Q else None
    return sumc[key]
def single(i):
    s,A=sets[i]; return s % k == 0 and TG.get(s) in A
tc={}; negc={}
def variants(j):
    if j not in negc:
        s,C=sets[j]; out=[]
        for sg in (1,-1):
            for c in range(k):
                V=set()
                for y in C:
                    n,e=unpack(y); m=[0]*k
                    for i in range(k): m[(c+sg*i)%k]+=n[i]
                    V.add(pack(m,e))
                out.append(V)
        negc[j]=out
    return negc[j]
def pair(i, j):   # True if the two bundles (different nodes) always go back
    key=(i,j) if i<j else (j,i)
    if key not in tc:
        i,j=key; s,A=sets[i]; t,C=sets[j]; r=False
        if (s+t)%k==0 and (s+t)//k<=P:
            tg=TG[s+t]; need={tg-a for a in A}
            r=all(not need.isdisjoint(V) for V in variants(j))
        tc[key]=r
    return tc[key]
def plant(F):
    out=set()
    for x in F:
        n,e=unpack(x)
        for a in range(k):
            m=[0]*k
            for i in range(k): m[(a-i)%k]+=n[i]
            f=list(e); m[a]+=1; f[a]+=1
            if max(m)<=P and max(f)<=P: out.add(pack(m,f))
    return frozenset(out)
# state: (F set, U ids of sub-bundles at the node, L ids of bundles deeper, code)
def dom(a, b): return a[1] <= b[1] and a[2] <= b[2] and a[0] <= b[0]
def add(lst, s):
    for t in lst:
        if dom(t, s): return
    lst[:] = [t for t in lst if not dom(s, t)]
    lst.append(s)
st={0:[(frozenset([0]), frozenset(), frozenset(), "")]}
types={}; last=0; t0=time.time()
for s in range(0, M+1):
    if s:
        st[s]=[]
        for c in range(1, s+1):
            for (pid, inner, code) in types.get(c, []):
                for q in st[s-c]:
                    F,U,L,qc=q
                    newU=set()
                    if pid is not None:
                        newU.add(pid)
                        for u in U:
                            w=padd(u,pid)
                            if w is not None: newU.add(w)
                        if any(single(u) for u in newU): continue
                    # pairs: deeper pieces of the new child with anything already there
                    if any(pair(a,b) for a in inner for b in U|L): continue
                    if any(pair(a,b) for a in newU for b in L): continue
                    FF = sumset(F, sets[pid][1]) if pid is not None else frozenset()
                    add(st[s], (FF, U|newU, L|inner, qc+"("+code+")"))
    # plant
    v=[]
    for (F,U,L,code) in st[s]:
        S=plant(F) if s+1<=Q else frozenset()
        pid=intern(S, s+1) if s+1<=Q else None
        if pid is not None and single(pid): continue
        inner=frozenset(U|L)
        sid = pid
        if any(x[1] <= inner and (x[0]==sid or (x[0] is not None and sid is not None and sets[x[0]][0]==sets[sid][0] and sets[x[0]][1]<=sets[sid][1])) for x in v): continue
        v.append((sid, inner, code))
    types[s+1]=v
    live=len(st[s])
    if live: last=s
    ex=st[s][0][3] if live else ""
    print(f"size {s}: states {live}, types(size {s+1}) {len(v)}, pieces {len(sets)}  {ex[:120]}  t={time.time()-t0:.0f}s", flush=True)
    if s > 2*last+2:
        print(f"CLOSED k={k} Q={Q}: largest irreducible child bundle has {last} edges"); break
