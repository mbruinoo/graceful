"""Independent check of a certificate made by spine.cpp (no search here, no code shared with it).
usage: check.py lines FILE            every ring and closing line, from the definition
       check.py replay FILE [exceptions]   the finite argument: from the start set and from every home set, every word keeps a run and can be
                                      closed.  A word that is not served makes the run fail (exit status 1); with the word "exceptions" those
                                      from the start set are listed and counted instead (for tables made with v on slot 0, WRITEUP.md section 3)
       check.py grow FILE COUNT SIZE SEED [K]   whole trees: COUNT random words to about SIZE nodes, assembled from the certificate, tested from the
                                      definition; a letter +b gets a random number of leaves up to K"""
import sys,random
if not __debug__:sys.exit('check.py: do not run with -O, the tests are assertions')
from collections import defaultdict
def load(f):
    S={'R':[],'C':[],'left':1}
    for l in open(f):
        a=l.split()
        if a[0]=='letters':S['L']=a[1:]
        elif a[0]=='start':S['start']=int(a[1])
        elif a[0]=='left':S['left']=int(a[1])
        elif a[0]=='home':S['home']=list(map(int,a[1:]))
        else:S[a[0]].append((tuple(map(int,a[1].split(','))),list(map(int,a[2:]))))
    return S
def bush(E,s,base):
    st=[];n=base
    for c in s:
        if c=='(':
            if st:E.append((st[-1],n))
            st.append(n);n+=1
        else:st.pop()
    return n
def tree(L,w,k=1):
    """edges, spine nodes, for each spine node the list of its extra leaves (k of them for a letter +b)"""
    E=[];n=0;sp=[];ex=[]
    for a in w:
        r=n;n=bush(E,L[a].lstrip('+'),n);x=[]
        if L[a][0]=='+':
            for _ in range(k):E.append((r,n));x.append(n);n+=1
        if sp:E.append((sp[-1],r))
        sp.append(r);ex.append(x)
    return n,E,sp,ex
def graceful(n,E,l):return len(l)==n and sorted(l)==list(range(n)) and len(E)==n-1 and sorted(abs(l[a]-l[b]) for a,b in E)==list(range(1,n))
def throat(E,l):
    """(p,q): every bracket passes over the gaps p..q (gap g is just before slot g); one-node tree: gap 1, the node low"""
    if not E:return 1,1
    lo=max(min(l[a],l[b]) for a,b in E)+1;hi=min(max(l[a],l[b]) for a,b in E);return lo,hi
def clones(L,w,E,sp,l,s,d,p):
    """slots of the leaves that may be doubled, one for each + letter; None if one is missing"""
    n=len(l);deg=defaultdict(list)
    for a,b in E:deg[a].append(b);deg[b].append(a)
    o={}
    for i,a in enumerate(w):
        if L[a][0]!='+':continue
        x=sp[i];good=None
        for y in deg[x]:
            if len(deg[y])>1 or y in sp:continue
            D=abs(l[x]-l[y])
            if any((abs(l[u]-l[v])>D)!=(min(l[u],l[v])<l[y]<max(l[u],l[v])) for u,v in E if y not in(u,v)):continue
            if l[y]<s:continue
            if p is not None:
                e=l[sp[-1]]
                if (e<l[y]<p) if e<p else (p<=l[y]<e):continue
            good=y;break
        if good is None:return None
        o[i]=good
    return o
def lines(S):
    L=S['L'];R={};C={}
    for w,v in S['R']:
        s,d,l=v[0],v[1],v[2:];n,E,sp,ex=tree(L,w);assert graceful(n,E,l) and l[sp[0]]==s;lo,hi=throat(E,l);assert lo==hi and s<lo
        e=l[sp[-1]];assert d==(lo-1-e if e<lo else e-lo);c=clones(L,w,E,sp,l,s,d,lo);assert c is not None;R.setdefault(w,{})[s,d]=(l,lo,c)
    for w,v in S['C']:
        s,l=v[0],v[1:];n,E,sp,ex=tree(L,w);assert graceful(n,E,l) and l[sp[0]]==s;c=clones(L,w,E,sp,l,s,None,None);assert c is not None;C.setdefault(w,{})[s]=(l,c)
    # one spine node, nothing hung on it: slot 0, depth 0
    return R,C
def replay(S,R,C):
    L=S['L'];A=range(len(L));mx=max(map(len,list(R)+list(C)));pre=set()
    for w in list(R)+list(C):
        for i in range(1,len(w)+1):pre.add(w[:i])
    H=sorted(set(S['home']),key=lambda x:bin(x).count('1'));tot=0;exc=[];lw=[0,0];low=[h for h in H if not any(g!=h and g&h==g for g in H)]
    nx={}
    for w in pre:
        T=[0]*8;K=0
        for (s,d) in R.get(w,{}):T[s]|=1<<d;K|=1<<s
        for s in C.get(w,{}):K|=1<<s
        nx[w]=(T,K)
    r=S['left'];memo={}
    def step(st,a):
        t=[];M=0;K=False
        for w,m in st:
            u=w+(a,)
            if u not in pre:continue
            t.append((u,m));T,k=nx[u];K|=bool(k&m)
            for s in range(8):
                if m>>s&1:M|=T[s]
        return tuple(t),M,K
    def tails(st,k):   # every tail of at most k letters can be closed from the cuts made so far
        if k==0:return True
        if (st,k) not in memo:
            o=True
            for a in A:
                t,M,K=step(st,a)
                if not K or not tails(t,k-1):o=False;break
            memo[st,k]=o
        return memo[st,k]
    for q,M0 in enumerate([S['start']]+low):
        seen=set();F=[((((),M0),),())]
        while F:
            G=[]
            for st,wd in F:
                for a in A:
                    t,M,K=step(st,a);tot+=1;w2=wd+(a,);lw[q>0]=max(lw[q>0],len(w2))
                    assert t,('no run left',M0,w2)
                    if not K:
                        if q==0:exc.append(w2)
                        else:assert len(w2)<r,('no closing line',M0,w2)   # such a word is served from the older cuts, checked before landing on M0
                    if M:t+=(((),M),)
                    if any(h&M==h for h in low) and (K or q) and tails(t,r-1):continue
                    if t not in seen:seen.add(t);G.append((t,w2))
            F=G
    return tot,len(low),exc,lw
def assemble(S,R,C,word,ks):
    """the whole line of the tree of a word, from rings and one closing line; ks[i] = leaves of the i-th node if its letter is +b"""
    L=S['L'];n=len(word);mx=max(map(len,list(R)+list(C)));M=[{} for _ in range(n+1)]
    for s in range(8):
        if S['start']>>s&1:M[0][s]=None
    end=None
    for j in range(1,n+1):
        for i in range(max(0,j-mx),j):
            w=tuple(word[i:j])
            for (s,d) in R.get(w,{}):
                if s in M[i]:M[j].setdefault(d,(i,s,'R')) if random.random()<.5 else M[j].__setitem__(d,(i,s,'R'))
            if j==n:
                for s in C.get(w,{}):
                    if s in M[i]:end=(i,s,'C')
    if M[n]:end=random.choice(list(M[n].values()));d=[x for x in M[n] if M[n][x]==end][0]
    if end is None:return None
    P=[];j=n;c=end;dd=None if end[2]=='C' else d
    while True:
        i,s,k=c;P.append((i,j,s,dd,k))
        if i==0:break
        dd=s;j=i;c=M[i][s]
    P.reverse();tot,E,sp,ex=1,[],[],[]
    # build slots
    N=0;E=[];slot={};prev=None;p=0;t=None
    for i,j,s,d,k in P:
        w=tuple(word[i:j]);l,cl=(R[w][s,d][0],R[w][s,d][2]) if k=='R' else C[w][s]
        n0,E0,sp0,ex0=tree(L,w);lab={u:l[u] for u in range(n0)};q=R[w][s,d][1] if k=='R' else None;Ed=list(E0)
        for h,y in cl.items():  # double y away from its parent
            x=sp0[h]
            for _ in range(ks[i+h]-1):
                z=len(lab);Y=lab[y];new=Y+1 if Y>lab[x] else Y;side=Y
                for u in lab:
                    if lab[u]>=new:lab[u]+=1
                lab[z]=new;Ed.append((x,z))
                if q is not None and side<q:q+=1
        m=len(lab);assert lab[sp0[0]]==s
        if prev is None:slot=lab;p=q
        else:
            low=slot[prev]<p;assert (p-1-slot[prev] if low else slot[prev]-p)==s
            for u in slot:
                if slot[u]>=p:slot[u]+=m
            for u in lab:slot[N+u]=p+m-1-lab[u] if low else p+lab[u]
            if q is not None:p=p+m-q if low else p+q
        E+=[(N+a,N+b) for a,b in Ed]
        if prev is not None:E.append((prev,N+sp0[0]))
        prev=N+sp0[-1];N+=m
        if q is not None and Ed:
            assert all(min(slot[a],slot[b])<p<=max(slot[a],slot[b]) for a,b in E)
    want=sum(L[a].count('(') for a in word)+sum(ks[i] for i,a in enumerate(word) if L[a][0]=='+');assert N==want
    assert graceful(N,E,[slot[u] for u in range(N)]);return N,E,slot
if __name__=='__main__':
    S=load(sys.argv[2]);R,C=lines(S);print('letters',len(S['L']),'| rings',sum(map(len,R.values())),'closing lines',sum(map(len,C.values())),'| all correct, longest ring',max(len(v[0]) for x in R.values() for v in x.values()))
    if sys.argv[1]=='replay':
        t,h,e,lw=replay(S,R,C);show=lambda w:' '.join(S['L'][a] for a in w)
        listed=sys.argv[3:4]==['exceptions']
        print('replay from',S['start'],'and',h,'smallest home sets:',t,'cases,',len(e),'unserved | longest word followed before a landing or a repeated state: from the start',lw[0],', from a home set',lw[1])
        if e:
            print('words from the start set that are NOT SERVED:',len(e),[show(x) for x in (e if listed else e[:3])])
            if not listed:sys.exit('FAILED: %d words from the start set are not served'%len(e))
    if sys.argv[1]=='grow':
        cnt,size,seed=map(int,sys.argv[3:6]);K=int(sys.argv[6]) if len(sys.argv)>6 else 4;random.seed(seed);done=0;non=0;big=0
        while done<cnt:
            W=[random.random()**2 for _ in S['L']];word=[];z=0;goal=random.randint(1,size);ks=[]
            while z<goal:
                a=random.choices(range(len(S['L'])),W)[0];k=random.randint(1,K);word.append(a);ks.append(k);z+=S['L'][a].count('(')+(k if S['L'][a][0]=='+' else 0)
            r=assemble(S,R,C,word,ks);done+=1
            if r is None:non+=1;print('   none:',' '.join(S['L'][a] for a in word)[:200])
            else:big=max(big,r[0])
        print(cnt,'random trees assembled, largest',big,'nodes, each tested from the definition: 0 wrong,',non,'without a line')
