"""Referee A: Lemma 2 (two piles) from the text alone; Lemma 1's numbers replaced by a searched small set <= E.
usage: python3 -I lemma2_A.py"""
import random
from collections import Counter,deque
def seed(ch,rng,root):
    """numbers, root 0, positive numbers = lengths as sets, in a small range: children x, p-x; path x, p-x, p-2x; half"""
    order=[root]
    for v in order: order+=ch[v]
    n=len(order); ht={}
    for v in reversed(order): ht[v]=max([ht[c]+1 for c in ch[v]],default=0)
    if n==1: return {root:0},0
    E=4*n
    while True:
        for _ in range(60):
            lab={root:0}; U=set(); todo=[(root,list(ch[root]))]; ok=True
            def put(ps):
                xs=[x for _,x in ps]
                if min(xs)<=0 or max(xs)>E or len(set(xs))<len(xs) or U&set(xs): return False
                for v,x in ps: lab[v]=x; U.add(x)
                return True
            while todo and ok:
                v,c=todo.pop(); p=lab[v]; rng.shuffle(c); c.sort(key=lambda y:ht[y])
                if p==0:
                    for y in c:
                        ok=ok and any(put([(y,4*rng.randint(1,E//4))]) for _ in range(40)); todo.append((y,list(ch[y])))
                    continue
                if len(c)%2:
                    y=c.pop()
                    if ht[y]>=2:
                        y2=max(ch[y],key=lambda t:ht[t]); y3=max(ch[y2],key=lambda t:ht[t])
                        ok=any((lambda x:put([(y,x),(y2,p-x),(y3,p-2*x)]))(4*rng.randint(1,max(1,p//8))) for _ in range(40))
                        todo+=[(y,[t for t in ch[y] if t!=y2]),(y2,[t for t in ch[y2] if t!=y3]),(y3,list(ch[y3]))]
                    else: ok=p%2==0 and put([(y,p//2)]); todo.append((y,list(ch[y])))
                for y,z in zip(c[::2],c[1::2]):
                    ok=ok and any((lambda x:put([(y,x),(z,p-x)]))(4*rng.randint(1,max(1,p//4))) for _ in range(40)); todo+=[(y,list(ch[y])),(z,list(ch[z]))]
            if ok and not todo:
                par={c:v for v in ch for c in ch[v]}
                assert len(lab)==n and U=={abs(lab[v]-lab[par[v]]) for v in order[1:]}
                return lab,max(lab.values())
        E+=4*(1+E//16)
def two(adj,leaves,u,v,rng,extraE=0):
    """adj: tree of the nodes that are not leaves; leaves[x] = pile. Returns case, checks gracefulness."""
    q=len(adj); N=q-1+sum(leaves.values())
    core={x:set(adj[x]) for x in adj}; rem=dict(leaves); new=[q*10]
    fam={}                                       # core leaf -> parent
    for x in adj:
        if x not in(u,v) and leaves[x]:
            for _ in range(2-leaves[x]%2):
                y=new[0]; new[0]+=1; core[y]={x}; core[x].add(y); fam[y]=x; rem[x]-=1
    assert len(core)<=3*q and all(rem[x]%2==0 for x in rem if x not in(u,v))
    num={}; used={x:[] for x in adj}              # leaves: numbers by parent
    def path(a,b):
        pr={a:None}; Q=deque([a])
        while Q:
            x=Q.popleft()
            for y in core[x]:
                if y not in pr: pr[y]=x; Q.append(y)
        r=[b]
        while r[-1]!=a: r.append(pr[r[-1]])
        return r[::-1]
    pa=path(u,v); e=None
    if len(pa)==2: case='a'; cut=[(u,v)]
    else:
        e=pa[1]; zs=[z for z in core[e] if z not in(u,v)]
        if zs: case='b'; z=rng.choice(sorted(zs)); cut=[(u,e)]
        else:
            w=e; c=[(s,x,y) for s in(u,v) for x in core[s] if x!=w for y in core[x] if y!=s]
            if c:
                case='c'; s,e,z=rng.choice(sorted(c))
                if s==v: u,v=v,u
                cut=[(u,w),(w,v)]
            else: case='d'
    if case=='d':
        w=pa[1]; assert leaves[w]==0 and len(core)==3
        j=leaves[v]; lab={u:0,v:1,w:j+2}; used[v]=list(range(2,j+2)); used[u]=list(range(j+3,N+1))
        num=lab
    else:
        # reduced tree
        rep={x:x for x in core}; rep[v]=u
        if case!='a': rep[z]=e
        red={}
        for x in core:
            if case=='c' and x==w: continue
            for y in core[x]:
                if case=='c' and y==w: continue
                if (x,y) in cut or (y,x) in cut: continue
                a,b=rep[x],rep[y]
                if a!=b: red.setdefault(a,set()).add(b)
        red.setdefault(u,set())
        ch={}; seen={u}; Q=[u]
        for x in Q:
            ch[x]=[y for y in red[x] if y not in seen]; seen|=set(ch[x]); Q+=ch[x]
        assert len(seen)==len(core)-{'a':1,'b':2,'c':3}[case] and sum(len(red[x]) for x in red)==2*len(seen)-2
        lab,mx=seed(ch,rng,u); E=max(mx,1)+extraE
        P=(N-E)//2*2; assert P>4*E,(P,E); assert 0<=N-P<=E+1
        for x in core:
            if case=='c' and x==w: continue
            num[x]=lab[rep[x]]
        num[v]=P
        if case!='a': num[e]+=P
        if case=='c': num[w]=P-num[z]
        nums=Counter(num.values()); lens=Counter(abs(num[x]-num[y]) for x in core for y in core[x] if x<y)
        assert max(nums.values())==1 and max(lens.values())==1
        S=set(lab.values())-{0}; extra={P} if case!='a' else {P}
        if case in 'bc': extra|={P+num[z]}
        if case=='c': extra|={P-num[z]}
        for i in sorted(S-set(lens)): 
            c=[l for l in(P-i,P+i) if l in lens and l not in extra]; assert len(c)==1,(case,i,c)
            used[v].append(c[0])
        A=set(nums)|set(used[v]); B=set(lens)|{abs(P-x) for x in used[v]}
        assert A-{0}==B and len(A)==len(nums)+len(used[v]) and max(A)<=N
        for x in list(range(1,E+1))+list(range(P-E,N+1)):
            if x not in A: used[u].append(x)
        assert len(used[u])+len(used[v])<=3*E+1
        L=E+1
        def pairs(ps,hi):
            nonlocal L
            if not ps: return
            k=len(ps); X=set()
            for i,(p,x) in enumerate(ps):
                for y in ((L+i+p,P-(L+i))): assert y not in X; X.add(y); used[x].append(y)
            T=set(range(L,L+k+E))|set(range(P-L-k-E+1,P-L+1)); assert X<=T and L+k+E<=P//2
            used[hi]+=sorted(T-X); assert len(T-X)==2*E; L+=k+E
        if case!='a' and rem[e]: pairs([(num[z],e)]*(rem[e]//2),u)
        pairs(sorted((num[x],x) for x in adj if x not in(u,v) and not(case!='a' and x==e) for _ in range(rem[x]//2)),v)
        ru,rv=leaves[u]-len(used[u]),leaves[v]-len(used[v]); assert ru>=0<=rv and (ru+rv)%2==1 and ru+rv==P-2*L+1,(ru,rv)
        xs=list(range(L,P//2)); used[u if ru%2 else v].append(P//2)
        for i,x in enumerate(xs): used[u if i<ru//2 else v]+=[x,P-x]
        for y in fam: used[fam[y]].append(num.pop(y))
    allN=list(num.values())+[x for t in used.values() for x in t]
    allL=[abs(num[x]-num[y]) for x in adj for y in adj[x] if x<y]+[abs(num[x]-y) for x in adj for y in used[x]]
    assert all(len(used[x])==leaves[x] for x in adj)
    assert sorted(allN)==list(range(N+1)) and sorted(allL)==list(range(1,N+1))
    return case
def shape(k,q,rng):
    adj={i:set() for i in range(q)}
    for i in range(1,q):
        p={'path':i-1,'star':0,'random':rng.randrange(i),'binary':(i-1)//2,'double':i%2 if i>1 else 0}[k]; adj[i].add(p); adj[p].add(i)
    return adj
if __name__=='__main__':
    rng=random.Random(7); C=Counter(); M=Counter()
    for k in('path','star','random','binary','double'):
        for q in(2,3,4,5,6,8,11):
            for it in range(24):
                adj=shape(k,q,rng); u,v=rng.sample(range(q),2)
                mode=it%4; big=6000*q
                lv={x:{0:0,1:big,2:rng.choice([0,1,2,3,7,50]),3:rng.choice([1,2,big-1])}[mode] for x in adj}
                for x in adj:
                    if len(adj[x])==1 and lv[x]==0: lv[x]=rng.choice([1,2]) if mode else 1
                lv[u]=big; lv[v]=big+rng.choice([0,1,1000,10**4])
                C[two(adj,lv,u,v,rng)]+=1; M[mode]+=1
    print("graceful every time, by case of 3.1:",dict(C)," by kind of piles (none else / equal / mixed / just under):",dict(M))
