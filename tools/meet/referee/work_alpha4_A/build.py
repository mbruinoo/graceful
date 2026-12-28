import sys, random, collections
from common import build, alpha_ok, BR
SZ={c:1+sum(1+k for k in BR[c]) for c in '012abcde'}
SPLIT={'0':[('d','d')],'1':[('d','a'),('a','d')],'2':[('d','b'),('b','d')]}
def chunks(w,num,cap):
    i=0; out=[]
    if cap: out.append(num[:1]); i=1
    for c in w: out.append(num[i:i+SZ[c]]); i+=SZ[c]
    assert i==len(num); return out
def turn(w,num):
    n,E,_,_=build(w,False)
    col=[0]*n
    for u,v in sorted(E,key=lambda e:e[1]): pass
    adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    col=[None]*n; col[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if col[v] is None: col[v]=1-col[u]; st.append(v)
    sz=[col.count(0),col.count(1)]
    return [sz[col[i]]-1-num[i] for i in range(n)]
B=collections.defaultdict(list); T=collections.defaultdict(list); L=set('012abcde'); MAX=14
def load(path='rows.txt'):
    for line in open(path):
        f=line.split()
        w=f[2]
        if len(w)>MAX or not set(w)<=L: continue
        if f[0]=='B': B[(int(f[1]),w)].append((int(f[3]),f,False)); B[(int(f[3]),w[::-1])].append((int(f[1]),f,True))
        else: T[w].append((int(f[3]),f,False)); B[(int(f[3]),w[::-1]+'e')].append((int(f[5]),f,True))
def block(word,f,rev):
    """own numbers in the order of build(word, False) for the row used as block"""
    if f[0]=='B':
        num=list(map(int,f[5:]))
        if not rev: assert f[2]==word; return num
        ch=chunks(f[2],num,False)[::-1]
    else:
        num=list(map(int,f[5:])); assert rev
        ch=chunks(f[2],num,True)[::-1]
    return turn(word,[x for c in ch for x in c])
def colours(n,E):
    adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    col=[None]*n; col[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if col[v] is None: col[v]=1-col[u]; st.append(v)
    return col
def ring(u,old,v,blk):
    """old: numbers for cap+u; blk: numbers for v (no cap). returns numbers for cap+u+v"""
    n,E,_,x=build(u,True) if u else (1,[],None,0)
    col=colours(n,E); Ec=col[x]; sE=col.count(Ec); sF=n-sE
    m,E2,f,_=build(v,False); c2=colours(m,E2); Y=c2[f]
    return old+[blk[i]+(sF if c2[i]==Y else sE) for i in range(m)]
def shared(u,y,z,l,first_is_y,old,v,blk):
    """old: numbers for cap+u+y; blk: numbers for z+v; result cap+u+l+v"""
    n,E,_,x=build(u+y,True); col=colours(n,E); Ec=col[x]; sE=col.count(Ec); sF=n-sE
    m,E2,f,_=build(z+v,False); c2=colours(m,E2); Y=c2[f]
    nb=[blk[i]+(sE-1 if c2[i]==Y else sF) for i in range(m)]
    assert nb[f]==old[x], "shared node disagrees"
    pre=old[:x]; ybr=old[x+1:]; zbr=nb[1:SZ[z]]; rest=nb[SZ[z]:]
    return pre+[old[x]]+(ybr+zbr if first_is_y else zbr+ybr)+rest
class Builder:
    def __init__(s,w):
        s.w=w; s.reach=[dict() for _ in range(len(w)+1)]; s.reach[0][0]=('cap',)
        s.sh={}  # i -> list of shared starts
    def zstart(s,i):
        if i in s.sh: return s.sh[i]
        out=[]; w=s.w
        for y,z in SPLIT.get(w[i],[]):
            src=s.ends(i,y).get(0)
            if src is not None: out.append((y,z,src))
        s.sh[i]=out; return out
    def ends(s,i,y):
        """places reachable for w[:i]+y -> how"""
        w=s.w; word=w[:i]+y; res={}
        for q,f,r in T.get(word,[]):
            if not r: res.setdefault(q,('T',f))
        for k in range(max(0,i-MAX),i+1):
            seg=w[k:i]+y
            for p in list(s.reach[k]):
                for q,f,r in B.get((p,seg),[]): res.setdefault(q,('ring',k,p,seg,f,r))
            if k<i:
                for y2,z,src in s.zstart(k):
                    seg2=z+w[k+1:i]+y
                    for q,f,r in B.get((0,seg2),[]): res.setdefault(q,('sh',k,y2,z,src,seg2,f,r))
        return res
    def run(s):
        w=s.w; n=len(w)
        for j in range(1,n+1):
            y=w[j-1]
            s.reach[j]=s.ends(j-1,y)
        return s.reach[n]
    def nums(s,how,pos=None):
        """numbers of cap+prefix for a way 'how'"""
        if how[0]=='cap': return [0]
        if how[0]=='T': return list(map(int,how[1][5:]))
        if how[0]=='ring':
            _,k,p,seg,f,r=how
            u=s.w[:k]; old=s.nums(s.reach[k][p])
            return ring(u,old,seg,block(seg,f,r))
        _,k,y,z,src,seg,f,r=how
        u=s.w[:k]; old=s.nums(src); l=s.w[k]; v=seg[1:]
        first=None
        for a,b in [SPLIT[l][0]]: first = (y==a and z==b)
        return shared(u,y,z,l,first,old,v,block(seg,f,r))
def parity(w):
    import re
    m=re.fullmatch(r'[e0]([ac][e0])+',w)
    return bool(m) and ((len(w)-1)//2)%2==1
def solve(w):
    """w = inner letters; returns labelling of the whole tree (word w+'e') or None"""
    full=w+'e'; b=Builder(full); r=b.run()
    if not r: return None
    how=next(iter(r.values()))
    return b.nums(how)
def ok_whole(w,num):
    n,E,_,_=build(w+'e',True)
    return len(num)==n and alpha_ok(n,E,num) is not None
def rand_word(rng,target):
    al='012abcde'; w=''; n=2
    kind=rng.randrange(4)
    if kind==0:
        while n<target: c=rng.choice(al); w+=c; n+=SZ[c]
    elif kind==1:
        per=''.join(rng.choice(al) for _ in range(rng.randint(1,6)))
        while n<target: c=per[len(w)%len(per)]; w+=c; n+=SZ[c]
    elif kind==2:
        sub=rng.sample(al,rng.randint(1,3))
        while n<target: c=rng.choice(sub); w+=c; n+=SZ[c]
    else:
        while n<target:
            seg='e'*rng.randint(1,40) if rng.random()<.5 else ''.join(rng.choice(al) for _ in range(rng.randint(1,4)))
            w+=seg; n+=sum(SZ[c] for c in seg)
    return w,n
if __name__=="__main__":
    load(); sys.setrecursionlimit(100000)
    rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
    st=collections.Counter(); joins=collections.Counter(); mx=0
    while st['built']+st['unbuilt']+st['wrong']<N:
        w,n=rand_word(rng,rng.randint(28,1000) if rng.random()<.5 else rng.randint(28,120))
        if n<28 or n>1000: continue
        if parity(w): st['parity']+=1; continue
        num=solve(w)
        if num is None: st['unbuilt']+=1; print("UNBUILT",n,w); continue
        if ok_whole(w,num): st['built']+=1; mx=max(mx,n)
        else: st['wrong']+=1; print("WRONG",w)
    print(dict(st),"max nodes",mx)
