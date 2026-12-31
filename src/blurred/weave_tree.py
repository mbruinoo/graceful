"""Whole trees by the weave (PATHLIKE.md section 4.3).  Tree = stretches (u,v,edges).  Final check is independent of the builder: numbers 0..N once, lengths 1..N once, contract degree-2 nodes and compare stretches with the input."""
import sys,random,itertools,time
from collections import Counter,defaultdict
sys.path.insert(0,'src/blurred')
from weave import Build,find_swap,Abort
SW=find_swap()
def sides(S):
    adj=defaultdict(list)
    for i,(u,v,l) in enumerate(S): adj[u].append((v,l,i));adj[v].append((u,l,i))
    r=S[0][0];sd={r:0};st=[r]
    while st:
        u=st.pop()
        for v,l,_ in adj[u]:
            if v not in sd: sd[v]=(sd[u]+l)%2;st.append(v)
    return adj,sd
def assign(adj,sd,k):
    """who is served where.  returns z2, centre ('leaf',z1) or ('branch',v), list of (group of branches, leaves for each)"""
    L=[v for v in adj if len(adj[v])==1];B=[v for v in adj if len(adj[v])>2]
    for z2 in L:
        rest=[x for x in L if x!=z2]
        opts=[('leaf',z) for z in rest]+[('branch',v) for v in B]
        for c in opts:
            lv=[x for x in rest if c!=('leaf',x)]
            need={v:len(adj[v])-2+(c==('branch',v)) for v in B}
            nl=sum(sd[x]==0 for x in lv)
            for a0 in itertools.product(*[range(need[v]+1) for v in B]):   # number of side-0 leaves for each branch
                if sum(a0)!=nl: continue
                same={v:(x if sd[v]==0 else need[v]-x) for v,x in zip(B,a0)}
                if c[0]=='branch' and (same[c[1]]%2 or same[c[1]]!=need[c[1]]): continue
                odd=[v for v in B if same[v]%2]
                if any(same[v]!=need[v] for v in odd) or any(sum(sd[v]==s for v in odd)%2 for s in(0,1)): continue
                if any(same[v]//2>k-1-(v in odd) for v in B): continue
                pools={s:[x for x in lv if sd[x]==s] for s in(0,1)};give={}
                for v in B: give[v]=([pools[sd[v]].pop() for _ in range(same[v])],[pools[1-sd[v]].pop() for _ in range(need[v]-same[v])])
                gr=[[v] for v in B if v not in odd]
                for s in(0,1):
                    o=[v for v in odd if sd[v]==s];gr+=[o[i:i+2] for i in range(0,len(o),2)]
                return z2,c,gr,give
def build(S,k=3,verbose=False):
    N=sum(l for *_,l in S);adj,sd=sides(S);A=assign(adj,sd,k);assert A,'no assignment'
    z2,c,groups,give=A;st={x:adj[x][0][2] for x in adj if len(adj[x])==1};inc={v:[i for *_,i in adj[v]] for v in adj}
    m=len(S);last=st[z2];order=[i for i in range(m) if i!=last]+[last];w=3**k;arc=lambda t:t[1] is not None
    RT,RS,RF=220 if k==3 else 400,160 if k==3 else 300,900 if k==3 else 3000
    def run(shifts,total,rho,C,parity):
        B=Build(k);G=B.G;q=B.q
        def lines(js): return [(q-3**j,q+3**j) for j in js]
        cside=sd[c[1]];B.fan(cside,None)
        def arcs(want):  # distinct arcs at positions
            taken=[]
            def t(tok):
                if arc(tok) and tok[1] not in taken: taken.append(tok[1]);return True
                return False
            # want-tests are evaluated for all tokens; so choose explicitly
            gs=[]
            for t0 in B.tok:
                if arc(t0) and t0[1] not in gs: gs.append(t0[1])
            assert len(gs)>=len(want);return [(p,(lambda g:(lambda tok:tok[1]==g))(g)) for p,g in zip(want,gs)]
        B.mark[c[1]]=B.node(q)
        if c[0]=='leaf': B.tok[q]=[st[c[1]],None]
        else:
            v=c[1];lo=give[v][0];ln=lines(range(len(lo)//2));f=[p for x in ln for p in x]
            for p,x in zip(f,lo): B.mark[x]=B.node(p);B.closeleaf(B.tok[p],st[x])
            B.branch([dict(pos=q,out=inc[v],lines=ln)],[])
        for g in groups:
            if c==('branch',g[0]) : continue
            r=RT+(B.side!=sd[g[0]])
            if len(g)==1:
                v=g[0];lo,hi=give[v];ln=lines(range(len(lo)//2));f=[p for x in ln for p in x]
                B.route(arcs([q]+f+[G.b[i] for i in range(len(hi))]),r,0)
                B.closeleaf(B.tok[q],inc[v][0]);B.mark[v]=B.node(q);B.hn=hi
                for p,x in zip(f,lo): B.mark[x]=B.node(p);B.closeleaf(B.tok[p],st[x])
                B.branch([dict(pos=q,out=inc[v][1:],lines=ln)],[st[x] for x in hi])
            else:
                v1,v2=g;o=q-4;D=[];req=[]
                for v,p,lf in((v1,o,o+1),(v2,o+3,o+2)):
                    lo=give[v][0];ln=[(p-3**j,p+3**j) for j in range(2,2+(len(lo)-1)//2)]
                    D.append((v,p,lf,lo,ln));req+=[p,lf]+[x for y in ln for x in y]
                B.route(arcs(req),r,0);X=[]
                for v,p,lf,lo,ln in D:
                    B.closeleaf(B.tok[p],inc[v][0]);B.mark[v]=B.node(p)
                    for y,x in zip([lf]+[x for y in ln for x in y],lo): B.mark[x]=B.node(y);B.closeleaf(B.tok[y],st[x])
                    X.append(dict(pos=p,out=inc[v][1:],lines=ln,swap=[(lf,p)]))
                B.branch(X,[])
        for _ in range(shifts): B.route(arcs([q,q+1]),RT//4,0);B.shift()
        # give the free arcs to stretches: stretch i shall have C[i] strands
        have=Counter(t[0] for t in B.tok if t[0] is not None);gs=[]
        for t in B.tok:
            if arc(t) and t[1] not in gs: gs.append(t[1])
        for i in range(m):
            assert (C[i]-have[i])%2==0 and C[i]>=have[i],(C,have)
            for _ in range((C[i]-have[i])//2):
                g=gs.pop()
                for t in B.tok:
                    if t[1]==g:t[0]=i
        assert not gs;top=B.row
        if rho is None: return top,B
        def pick(i,avoid=()):
            c=[t for t in B.tok if t[0]==i];
            for t1 in c:
                for t2 in c:
                    if t1 is not t2 and t1[1]!=t2[1] and arc(t1) and id(t1) not in avoid and id(t2) not in avoid and (arc(t2) or c[0]): return t1,t2
            raise Abort('stretch %d has too few strands'%i)
        for r,i,j in sorted(rho):
            h=max((x for x in range(m)),key=lambda x:sum(arc(t) for t in B.tok if t[0]==x)-4*(x==i))
            o=q-4;src=[x for x in range(w) if G.b[x]//9==o//9][0]//9*9
            back=defaultdict(list)
            for x,y in SW[3]: back[x].append(src+y)
            (u1,u2)=(0,3);p=back[u1]+back[u2];t1,t2=pick(i);rest=[t for t in B.tok if t[0]==h and t is not t1 and t is not t2 and arc(t)]
            t3=next(t for t in rest if t[1] not in(t1[1],t2[1]));t4=next(t for t in rest if t[1] not in(t1[1],t2[1],t3[1]))
            ids=[id(t) for t in(t1,t2,t3,t4)]
            n=r-1-B.row;assert n>=RS,(r,B.row)
            B.route([(pp,(lambda I:(lambda tok:id(tok)==I))(I)) for pp,I in zip(p,ids)],n,0)
            B.swap(SW[3],SW[2],None,(1,2),[j,h])
        # closing: join the pieces of every stretch into one path
        end=top+total;want=[None]*w;pairs=[(q-i,q+i) for i in range(1,q+1)]
        lab=defaultdict(lambda:defaultdict(list))
        for t in B.tok: lab[t[0]][t[1]].append(id(t))
        for i in range(m):
            chain=[];E=lab[i].pop(None,[]);seq=[E[0]] if E else []
            for g,x in lab[i].items():
                assert len(x)==2;seq+=x
            seq+=E[1:]
            if i==last: want[q]=seq[-1];seq=seq[:-1]
            assert len(seq)%2==0
            if not E: raise Abort
            for a in range(0,len(seq),2): p,p2=pairs.pop();want[p]=seq[a];want[p2]=seq[a+1]
        assert not pairs
        fin=[(p,(lambda I:(lambda tok:id(tok)==I))(want[p])) for p in sorted(range(w),key=lambda p:p)]
        # parity: if the permutation is odd exchange two strands of one arc
        pos={id(t):x for x,t in enumerate(B.tok)};perm=[pos[want[p]] for p in range(w)];seen=set();odd=0
        for x in range(w):
            y=x;l=0
            while y not in seen: seen.add(y);y=perm[y];l+=1
            if l and l%2==0: odd^=1
        if odd:
            g=next(t[1] for t in B.tok if arc(t));x=[id(t) for t in B.tok if t[1]==g];a,b=want.index(x[0]),want.index(x[1]);want[a],want[b]=want[b],want[a]
        fin=[(p,(lambda I:(lambda tok:id(tok)==I))(want[p])) for p in range(w-2)]
        B.route(fin,end-B.row,0);assert [id(t) for t in B.tok]==want
        zs=B.side;B.close();B.mark[z2]=B.last;return B,zs
    # count edges at the top, for 0 and 1 shifts
    dummy=None
    def topinfo(sh):
        # strand counts are not known yet: use the least possible ones, rest to the last stretch
        base=[2]*m;base[last]=1
        for t in range(1): base[last]=w-2*(m-1)
        return run(sh,None,None,base,None)
    # the counts at the top have E strands 2 (1) each
    t0,B0=topinfo(0);J=B0.J;closing=2*J*(J+1)
    e0=len(B0.E);t1,B1=topinfo(1);de=len(B1.E)-e0;assert (de-2)%w==0
    s=next(s for s in range(w) if (N-e0-closing-s*de)%w==0);R=(N-e0-closing-s*de)//w
    top=run(s,None,None,[2 if i!=last else w-2*(m-1) for i in range(m)],None)[0]
    lam={i:l for i,(_,_,l) in enumerate(S)};C=[0]*m;acc=0;cc=0;rho=[]
    for i in order[:-1]:
        acc+=lam[i];n=2*round(acc/(2*(R+top)));C[i]=n-cc;cc=n
    C[last]=w-cc
    if R<8000 or min(C)<3: return None,('strands',C,R)
    # windows for the transfers
    n=len(order)-1;gap=2*RS+10;est=[]
    acc=0;cc=0;dl=[]
    for i in order[:-1]: acc+=lam[i];cc+=C[i];dl.append(round((acc-cc*(R+top))/2))
    def layout(dl):
        used=[];ex=[];est=[];G0=RS+300;X=G0
        def room(d):
            lo,hi=RS+100,R-RF-100
            for r2 in range(max(lo,lo-d),min(hi,hi-d),10):
                r1=r2+d
                if abs(d)>=G0 and all(abs(r1-u)>=G0 and abs(r2-u)>=G0 for u in used): used.extend([r1,r2]);return r1,r2
        for a,(i,j) in enumerate(zip(order,order[1:])):
            d=dl[a]
            if abs(d)<G0:      # a small correction: two pairs of transfers
                v=room(-2*X);d+=2*X
                if not v:return None
                ex+=[(v[0],i,j),(v[1],j,i)]
            v=room(d)
            if not v:return None
            est.append([v[0],i,j,v[1]])
        return est,ex
    lay=layout(dl)
    for it in range(6):
        if not lay:return None,('no room',R,dl)
        est,ex=lay
        rh=[(top+r1,i,j) for r1,i,j,r2 in est]+[(top+r2,j,i) for r1,i,j,r2 in est]+[(top+a,i,j) for a,i,j in ex]
        B,zs=run(s,R,rh,C,None);got=lengths(B.E)
        res=check(S,B,N);
        if res[0]: return B,('ok',N,'rows',B.row,'strands',C,'shifts',s)
        # repair by partial sums
        L=stretchlen(B,S,adj,sd,c,groups,give,got);print("   it",it,"R",R,"C",C,"want",[lam[i] for i in range(m)],"have",[L[i] for i in range(m)],res[1],flush=True) if verbose else None
        acc=0
        for a,i in enumerate(order[:-1]):
            acc+=lam[i]-L[i];assert acc%2==0,('parity',L,lam);dl[a]+=acc//2;est[a][0]+=acc//2
        z=sorted([e[0] for e in est]+[e[3] for e in est]+[a for a,_,_ in ex])
        if z[0]<RS+20 or z[-1]>R-RF-20 or any(b-a<RS+20 for a,b in zip(z,z[1:])): lay=layout(dl)
    return None,('not adjusted',L,lam)
def lengths(E):
    ad=defaultdict(list)
    for x,y in E: ad[x].append(y);ad[y].append(x)
    return ad
def walk(ad):
    sp=[x for x in ad if len(ad[x])!=2];out=[]
    for x in sp:
        for y in ad[x]:
            p,c,l=x,y,1
            while len(ad[c])==2: p,c=c,(ad[c][0] if ad[c][0]!=p else ad[c][1]);l+=1
            if x<c: out.append((x,c,l))
    return out
def canon(st):
    """canonical form of a tree with weighted stretches: smallest rooted code over all special nodes"""
    ad=defaultdict(list)
    for u,v,l in st: ad[u].append((v,l));ad[v].append((u,l))
    def code(x,p): return tuple(sorted((l,code(y,x)) for y,l in ad[x] if y!=p))
    return min(code(x,None) for x in ad)
def check(S,B,N):
    n0,n1=B.size;f=lambda z:z[1] if z[0]==0 else N-z[1]
    if len(B.E)!=N or n0+n1!=N+1: return False,('size',len(B.E),n0,n1,N)
    e=[(f(a),f(b)) for a,b in B.E]
    if sorted(abs(a-b) for a,b in e)!=list(range(1,N+1)): return False,'lengths'
    ad=lengths(e)
    if set(ad)!=set(range(N+1)): return False,'numbers'
    w=walk(ad);seen={0};st=[0]
    while st:
        for y in ad[st.pop()]:
            if y not in seen: seen.add(y);st.append(y)
    if len(seen)!=N+1: return False,'not connected'
    return canon(w)==canon(S),'shape'
def stretchlen(B,S,adj,sd,c,groups,give,ad):
    """present lengths of the stretches, by the marked special nodes"""
    d={frozenset((u,v)):l for u,v,l in walk(ad)};assert len(d)==len(S)
    return {i:d[frozenset((B.mark[u],B.mark[v]))] for i,(u,v,l) in enumerate(S)}
if __name__=='__main__':
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 7;R=random.Random(seed);limit=int(sys.argv[2]) if len(sys.argv)>2 else 150;M=130000
    shapes={'spider 3':[(0,1),(0,2),(0,3)],'spider 4':[(0,1),(0,2),(0,3),(0,4)],'H':[(0,1),(0,2),(0,3),(1,4),(1,5)],'spider 5':[(0,i) for i in range(1,6)],'degrees 3,4':[(0,1),(0,2),(0,3),(1,4),(1,5),(1,6)]}
    t=time.time();n=seed
    while time.time()-t<limit:
        name=list(shapes)[n%5];n+=1;mode=R.choice(['even','any','any','odd legs']);S=[]
        for u,v in shapes[name]:
            l=R.randrange(M,int(1.5*M));l+= l%2 if mode=='even' else (1-l%2 if mode=='odd legs' else 0);S.append((u,v,l))
        adj,sd=sides(S);A=assign(adj,sd,3)
        if not A: print(name,mode,'k=3 too narrow for this one');continue
        z2,c,gr,give=A;how='centre '+c[0]+'; '+' '.join('pair' if len(g)==2 else 'branch(%d same side, %d other)'%tuple(map(len,give[g[0]])) for g in gr if c!=('branch',g[0]))
        try: B,i=build(S)
        except (Abort,AssertionError) as e: B,i=None,('stopped',repr(e))
        print('OK  ' if B else 'NOT ',name,mode,[l for *_,l in S],how,i,flush=True)
