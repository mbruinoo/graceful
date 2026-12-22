"""Standalone replay of the spine theorem from the committed table.  Imports nothing from this folder, does no search, trusts nothing in the
table: each fact is tested from its definition.  Any failure, an unserved word included, prints FAILED and ends with exit status 1.
usage: replay.py TABLE [SMALL COUNT SIZE SEED]       (default 13 400 3000 1; TABLE may be .xz)

The theorem.  A tree with a path x1 .. xk such that at most 3 further nodes hang at each xi is graceful.  A letter says what hangs at xi, a word is
the whole tree.  The table has lines   R word s d slots   (a ring: throat line, first spine node on slot s below the throat, d nodes between the last
spine node and the throat) and   C word s slots   (a last piece: graceful line, first spine node on slot s, no throat needed).
Ring lemma: a piece with first slot s goes into the throat of any line whose last spine node is at depth s."""
import sys,lzma,random,time
class Failed(Exception):pass
def need(ok,*what):
    if not ok:raise Failed(' '.join(map(str,what)))
def forests(n,most=None):
    """all multisets of rooted trees with n nodes together, as sorted tuples of nested tuples"""
    if n==0:return {()}
    return {tuple(sorted(f+(t,))) for k in range(1,n+1) for t in forests(k-1) for f in forests(n-k)}
def parse(s):
    """'(()(()))' as nested sorted tuples"""
    st=[[]]
    for c in s:
        if c=='(':st.append([])
        else:
            need(c==')' and len(st)>1,'bad letter',s);x=tuple(sorted(st.pop()));st[-1].append(x)
    need(len(st)==1 and len(st[0])==1,'bad letter',s);return st[0][0]
def tree(B,word):
    """parent of each node (-1 for the first) in reading order, and the spine nodes"""
    par=[];spine=[]
    for a in word:
        up=[spine[-1] if spine else -1];spine.append(len(par))
        for c in B[a]:
            if c=='(':par.append(up[-1]);up.append(len(par)-1)
            else:up.pop()
    return par,spine
def graceful(par,slot):
    """n nodes on the slots 0..n-1, each once; n-1 brackets with the lengths 1..n-1, each once; one piece (each node but the first has an earlier parent)"""
    n=len(par)
    return (len(slot)==n and sorted(slot)==list(range(n)) and par[0]==-1 and all(0<=par[i]<i for i in range(1,n))
            and sorted(abs(slot[i]-slot[par[i]]) for i in range(1,n))==list(range(1,n)))
def load(f):
    H={};R={};C={}
    for l in (lzma.open(f,'rt') if f.endswith('.xz') else open(f)):
        t=l.split()
        if t[0] in('R','C'):
            w=tuple(map(int,t[1].split(',')));v=list(map(int,t[2:]));D,k,v=(R,(v[0],v[1]),v[2:]) if t[0]=='R' else (C,v[0],v[1:])
            need(k not in D.setdefault(w,{}),'line given twice',l);D[w][k]=v
        else:H[t[0]]=t[1:]
    return H,R,C
def pieces(B,R,C):
    """every ring and every last piece, from the definition.  Returns the throats, the largest size and the depths used"""
    G={};big=0;dep=set()
    for D in(R,C):
        for w,d in D.items():
            par,sp=tree(B,w);n=len(par);big=max(big,n)
            for k,l in d.items():
                need(graceful(par,l),'not a graceful line',w,k,l);s=k[0] if D is R else k;need(l[sp[0]]==s,'first slot is wrong',w,k,l)
                if D is C:continue
                # throat g: every bracket goes from a slot < g to a slot >= g
                g=max((min(l[i],l[par[i]]) for i in range(1,n)),default=0)+1
                need(all(max(l[i],l[par[i]])>=g for i in range(1,n)),'no throat',w,k,l);need(s<g,'first node above the throat',w,k,l)
                e=l[sp[-1]];need(k[1]==(g-1-e if e<g else e-g),'depth is wrong',w,k,l);G[w,k]=g;dep.add(k[1])
    return G,big,sorted(dep)
def closed(B,H,R,C):
    """The finite argument.  State: for each older cut still in reach, the letters since it and the set of depths there.  All states reached from the
    start set and from each home set are visited; in each, for each next letter, the word must be served (a ring or a last piece ends it).
    From a home set only words of at least r letters are asked.  A branch of the search stops only at a state seen before, or on a landing: the new
    set of depths contains a home set and each tail of 1..r-1 letters is served from the older cuts."""
    r=int(H['left'][0]);start=int(H['start'][0]);home=[int(x) for x in H['home']];low=[h for h in home if not any(k!=h and k&h==k for k in home)]
    A=range(len(B));go=[[-1]*len(B)];ring=[()];first=[0]            # the words of the table as a tree of prefixes
    def at(w):
        u=0
        for a in w:
            if go[u][a]<0:go[u][a]=len(go);go.append([-1]*len(B));ring.append(());first.append(0)
            u=go[u][a]
        return u
    for w,d in R.items():
        u=at(w);ring[u]+=tuple((1<<s,1<<t) for s,t in d)
        for s,t in d:first[u]|=1<<s
    for w,d in C.items():
        u=at(w)
        for s in d:first[u]|=1<<s
    def step(st,a):
        out=[];D=0;ok=False
        for u,M in st:
            v=go[u][a]
            if v<0:continue
            out.append((v,M));ok=ok or bool(first[v]&M)
            for s,t in ring[v]:
                if s&M:D|=t
        if D:out.append((0,D))
        return frozenset(out),D,ok
    memo={}
    def tails(st,k):
        if not k:return True
        if (st,k) not in memo:memo[st,k]=all(x[2] and tails(x[0],k-1) for x in (step(st,a) for a in A))
        return memo[st,k]
    cases=states=lands=far=0
    for q,h in enumerate([start]+low):
        seen={frozenset([(0,h)])};F=[(x,()) for x in seen]
        while F:
            N=[]
            for st,w in F:
                for a in A:
                    y,D,ok=step(st,a);w2=w+(a,);cases+=1;far=max(far,len(w2))
                    need(ok or (q>0 and len(w2)<r),'UNSERVED WORD from the set',h,':',' '.join(B[x] for x in w2))
                    if any(g&D==g for g in low) and tails(y,r-1):lands+=1;continue
                    if y not in seen:seen.add(y);N.append((y,w2))
            F=N
        states+=len(seen)
    return r,low,cases,states,lands,far
def build(B,start,R,C,G,word,rnd):
    """the whole line of a word: pieces laid from the outside in, each in the free interval lo..hi-1 left by the one before"""
    n=len(word);mx=max(map(len,[*R,*C]));cut=[{} for _ in range(n+1)];cut[0]={s:[] for s in range(8) if start>>s&1};last=[]
    for j in range(1,n+1):
        for i in range(max(0,j-mx),j):
            w=tuple(word[i:j])
            for s,t in R.get(w,()):
                if s in cut[i]:cut[j].setdefault(t,[]).append((i,s))
            if j==n:last+=[(i,s,None) for s in C.get(w,()) if s in cut[i]]
    last+=[(i,s,t) for t in cut[n] for i,s in cut[n][t]];need(last,'UNSERVED WORD',' '.join(B[x] for x in word));i,s,t=rnd.choice(last);P=[(i,n,s,t)]
    while i:j,t=i,s;i,s=rnd.choice(cut[i][s]);P.append((i,j,s,t))
    lo,hi=0,sum(B[a].count('(') for a in word);slot=[];w=None
    for i,j,s,t in reversed(P):
        W=tuple(word[i:j]);l=C[W][s] if t is None else R[W][s,t];m=len(l);g=m if t is None else G[W,(s,t)]
        need(t is not None or m==hi-lo,'last piece does not fill the gap')
        if w is not None and w<lo:l=[m-1-x for x in l];g=m if t is None else m-g        # the node it is joined to is below: mirror
        l=[lo+x if x<g else hi-m+x for x in l];slot+=l;w=l[tree(B,W)[1][-1]];lo+=g;hi-=m-g
    par,_=tree(B,word);need(graceful(par,slot),'whole tree is not graceful',word);return len(par),len(P)
def main(f,small=13,count=400,size=3000,seed=1):
    t0=time.time();say=lambda *a:print('[%4.0f s]'%(time.time()-t0),*a,flush=True);H,R,C=load(f);B=H['letters'];need('+' not in ''.join(B),'letters +b are not handled here')
    want={x for k in range(4) for x in forests(k)};have=[parse(b) for b in B];need(len(have)==len(set(have)) and set(have)==want,'the letters are not all the branches of at most 3 nodes')
    say('letters:',len(B),'= every way to hang at most 3 further nodes at a spine node')
    G,big,dep=pieces(B,R,C);say('pieces:',sum(map(len,R.values())),'rings and',sum(map(len,C.values())),'last pieces, each tested from the definition, 0 wrong; largest',big,'nodes; depths',dep)
    r,low,cases,states,lands,far=closed(B,H,R,C);sets=' '.join('{'+','.join(str(i) for i in range(8) if h>>i&1)+'}' for h in low)
    say('closed: r =',r,', home sets',sets,';',cases,'cases,',states,'states,',lands,'landings, 0 unserved words; longest word followed',far,'spine nodes')
    z=[b.count('(') for b in B];rnd=random.Random(seed);start=int(H['start'][0]);num=0;st=[((),0)]
    while st:
        w,k=st.pop()
        if w:build(B,start,R,C,G,w,rnd);num+=1
        st+=[(w+(a,),k+z[a]) for a in range(len(B)) if k+z[a]<=small]
    say('small trees: all',num,'words with at most',small,'nodes, each built whole and tested, 0 wrong')
    top=tot=0
    for q in range(count):   # odd q: a short pattern repeated; even q: random letters with random weights
        goal=rnd.randint(size//30,size if q%10<2 else size//10);p=[rnd.random()**rnd.choice([0,1,3,8]) for _ in B];per=[rnd.randrange(len(B)) for _ in range(rnd.randint(1,7))];w=[];k=0
        while True:
            a=per[len(w)%len(per)] if q%2 else rnd.choices(range(len(B)),p)[0]
            if k+z[a]>goal:break
            w.append(a);k+=z[a]
        n,_=build(B,start,R,C,G,w,rnd);top=max(top,n);tot+=n
    say('large trees:',count,'random or periodic words,',tot,'nodes in all, largest',top,'nodes, each built whole and tested, 0 wrong')
if __name__=='__main__':
    try:main(sys.argv[1],*map(int,sys.argv[2:]))
    except Failed as x:print('FAILED:',x,flush=True);sys.exit(1)
    print('REPLAY OK')
