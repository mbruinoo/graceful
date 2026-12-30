exec(open('t.py').read())
mode=sys.argv[1]
good=bad=nf=ctl=ctlbad=0;big=0;tight=0;why={}
NT=int(sys.argv[3])
for it in range(NT):
    t=T();M=rnd.choice([2,6,10,11,14,18,24,30]);n1=max(67,3*M+16)
    k=rnd.randrange(1,5)
    gs=[guest(rnd.choice([M,M,rnd.randrange(2,M+1)])) for _ in range(k)]
    def orient_g(g):
        adj,col,f,u=g;s=sum(c==col[u] for c in col);p=min(f[u],s-1-f[u]);return p,s-1-p
    st=[];prev=None
    for i in range(k+1):
        need=1
        if 0<i<k:
            a=orient_g(gs[i-1]);b=orient_g(gs[i])
            if a[1]>4 and b[0]>4: need=2;tight+=1
        if i==k and mode=='b': need=max(need,2)
        run=[]
        for j in range(need):
            ch,prev=chunk(t,word(n1,None),prev);run.append(ch)
        st.append(run)
        if i<k:
            col=1-t.col[prev];s=t.node(col);t.edge(prev,s);st.append(embed(t,s,gs[i]));prev=s
    first=st[0][0][0][1][0];lastv=st[-1][-1][-1][1][0]
    n=len(t.col);p=rnd.randrange(5);big=max(big,n)
    N=sum(c==t.col[lastv] for c in t.col)
    if mode=='a': e=rnd.randrange(5);last=('d',e);want=N-1-e
    else:
        a=st[-1][-1];G=sum(t.col[v]==t.col[lastv] for v in range(n) if v not in set(ids_of(a)))
        q=rnd.choice([G+1,G+2,N-1,N-2,rnd.randrange(G+1,N)]);last=('q',q);want=q
    try: lab=thm(t,st,p,last)
    except Fail as ex: nf+=1;why[str(ex)[:40]]=1;continue
    if check(t,lab,range(n)) and lab[first]==p and lab[lastv]==want: good+=1
    else: bad+=1
    # control: swap two places of one colour
    l2=dict(lab);x,y=rnd.sample([v for v in range(n) if t.col[v]==0],2);l2[x],l2[y]=l2[y],l2[x]
    if not check(t,l2,range(n)): ctlbad+=1
    ctl+=1
print(mode,'right',good,'wrong',bad,'notfound',nf,'controls rejected',ctlbad,'/',ctl,'tight pairs',tight,'largest',big,list(why)[:4])
