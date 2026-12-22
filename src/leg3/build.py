# ENOUGH LEAVES: a graceful line with v on slot 0 for any tree whose node v has enough leaves.
# ch: children lists of the tree without the leaves of v; node 0 = v.  python3 build.py seed count kmin kmax
import sys, random
def randtree(rng,k,mode=None):
    mode=mode or rng.choice(['any','deep','bushy','path','two'])
    ch={i:[] for i in range(k+1)}
    for i in range(1,k+1):
        p={'any':rng.randint(0,i-1),'deep':rng.randint(max(0,i-3),i-1),'bushy':rng.randint(0,min(i-1,3)),'path':i-1,'two':(i-1)//2}[mode]
        ch[p].append(i)
    return ch
def plan(ch):
    size={};ht={}
    order=[0]
    for u in order: order+=ch[u]
    for u in reversed(order): size[u]=1+sum(size[c] for c in ch[u]); ht[u]=1+max([ht[c] for c in ch[u]],default=-1)
    rest={u:list(ch[u]) for u in order}; steps={u:[] for u in order}; half={}
    for u in order[1:]:
        r=rest[u]
        if len(r)%2:
            tall=[c for c in r if ht[c]>=2]
            if tall:                                   # a way down of 3 nodes, keeping to the largest child at the second step
                c1=max(tall,key=lambda c:size[c]); c2=max((c for c in rest[c1] if rest[c]),key=lambda c:size[c]); c3=max(rest[c2],key=lambda c:size[c])
                r.remove(c1); rest[c1].remove(c2); rest[c2].remove(c3); steps[u].append((c1,c2,c3))
            else:
                z=min(r,key=lambda c:(len(rest[c])%2,size[c])); r.remove(z); half[u]=z
        r.sort(key=lambda c:-size[c])
        for i in range(0,len(r),2): steps[u].append((r[i+1],r[i]))   # smaller child low
    return order,steps,half,size
def forced(u,x,half):
    out=[(u,x)]
    while u in half:
        if x%2: return None
        u=half[u]; x//=2; out.append((u,x))
    return out
def build(ch,rng=None,step=4,last=None):      # last: a child of v that gets a higher slot than every other node
    order,steps,half,size=plan(ch); scale=1
    weight={}; four={}                                      # weight: size of what still hangs below u; four: a halving occurs there
    for u in reversed(order):
        kids=[c for s in steps[u] for c in s]+([half[u]] if u in half else [])
        weight[u]=1+sum(weight[c] for c in kids); four[u]=u in half or any(four[c] for c in kids)
    while True:
        pos={0:0}; used={0}; ok=True
        def put(L):
            S=[]
            for u,x in L:
                if x<=0: return False
                f=forced(u,x,half)
                if f is None: return False
                S+=f
            sl=[x for _,x in S]
            if len(set(sl))<len(sl) or used&set(sl): return False
            for u,x in S: pos[u]=x; used.add(x)
            return True
        for u in sorted(ch[0],key=lambda c:(c==last,size[c])):
            st=step if four[u] else 1; x=st*max(1,scale*size[u]//2)
            if u==last: x=max(x,st*(max(pos.values())//st+1))
            while not put([(u,x)]): x+=st
        for u in order[1:]:                                 # parents before children
            for s in steps[u]:
                x=pos[u]; st=step if any(four[c] for c in s) else 1; w=[weight[c] for c in s]
                aim=x*w[0]/(w[0]+w[1]) if len(s)==2 else x*w[0]/(2*w[0]+w[2]); m=(x-1)//st if len(s)==2 else (x-1)//2//st
                for a in sorted(range(st,st*m+1,st),key=lambda a:abs(a-aim)):
                    if put([(s[0],a),(s[1],x-a)]+([(s[2],x-2*a)] if len(s)==3 else [])): break
                else: ok=False; break
            if not ok: break
        if ok: return pos
        scale+=1
def brackets(ch,pos,N):
    E=[(min(pos[p],pos[c]),max(pos[p],pos[c])) for p in ch for c in ch[p]]; used=set(pos.values())
    return E+[(0,s) for s in range(1,N+1) if s not in used]
def graceful(E,N):
    if len(E)!=N or sorted(b-a for a,b in E)!=list(range(1,N+1)): return False
    p=list(range(N+1))
    def f(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for a,b in E:
        a,b=f(a),f(b)
        if a==b: return False
        p[a]=b
    return True
if __name__=='__main__':
    seed,cnt,lo,hi=map(int,sys.argv[1:5]); rng=random.Random(seed); bad=0; R={}
    for _ in range(cnt):
        for mode in ('any','deep','bushy','path','two'):
            k=rng.randint(lo,hi); ch=randtree(rng,k,mode); pos=build(ch); N=max(pos.values()); g=graceful(brackets(ch,pos,N),N); bad+=not g
            R.setdefault(mode,[]).append(N/k)
    print('k %d to %d: trees %d, not graceful %d; greatest slot / k, mean and max:'%(lo,hi,5*cnt,bad),' '.join('%s %.1f %.1f'%(m,sum(r)/len(r),max(r)) for m,r in R.items()))
