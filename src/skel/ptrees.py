# ptrees.py N COUNT SEED : trees T' on about N nodes with p marked at random; awkward families of src/w3/adv.py, random trees, spiders with bare legs.
import subprocess,random,sys
n,c,sd=map(int,sys.argv[1:4]); R=random.Random(sd); kinds=['armhub','equal','deep','combs','two','arms','bigone','hub3']; out=[]
for k in kinds: out+=[(k,l) for l in subprocess.run(['python3','src/w3/adv.py',k,str(sd),str(c),str(n-1),str(n)],capture_output=True,text=True).stdout.split()]
for _ in range(c):
    a=sorted(R.sample(range(1,n-1),2)); L=[a[0],a[1]-a[0],n-1-a[1]]; out.append(('spider','('+''.join('('*x+')'*x for x in L)+')'))
    P=[[] for _ in range(n)]
    for i in range(1,n): P[max(0,i-1-R.randrange(3)) if i>3 else 0].append(i)
    def g(u): return '('+''.join(map(g,P[u]))+')'
    out.append(('thin',g(0)))
for k,l in out:
    st=[];inner=[];o={}
    for i,h in enumerate(l):
        if h=='(': st.append(i)
        else:
            j=st.pop(); o[j]=i
            if st and i-j>1: inner.append(j)
    j=R.choice(inner); q=list(l); q[j]='['; q[o[j]]=']'; print(''.join(q))
