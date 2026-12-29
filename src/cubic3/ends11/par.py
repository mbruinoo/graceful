import sys,collections
CH={'e':None,'a':[],'b':[0],'c':[0,0],'d':[1],'f':[2],'g':[0,1],'h':[0,2],'i':[1,1],'j':[1,2],'k':[2,2]}
def tree(w):
    adj=[];col=[]
    def nw(u):
        adj.append([]);col.append(0 if u is None else 1-col[u])
        if u is not None: adj[u].append(len(adj)-1);adj[-1].append(u)
        return len(adj)-1
    prev=None;sp=[]
    for ch in w:
        s=nw(prev);sp.append(s);prev=s
        if CH[ch] is not None:
            r=nw(s)
            for k in CH[ch]:
                x=nw(r)
                for _ in range(k): nw(x)
    return adj,col,sp
def status(w,p,q):
    adj,col,sp=tree(w);N=[col.count(0),col.count(1)]
    known={sp[0]:p,sp[-1]:q}
    two=[v for v in range(len(adj)) if len(adj[v])==2]
    # per colour: sum over two-nodes known mod 2 if all two-nodes known, or all odd nodes known
    tot=0
    for c in (0,1):
        t=[v for v in two if col[v]==c]; o=[v for v in range(len(adj)) if col[v]==c and len(adj[v])!=2]
        if all(v in known for v in t): tot+=sum(known[v] for v in t)
        elif all(v in known for v in o): tot+=N[c]*(N[c]-1)//2-sum(known[v] for v in o)
        else: return 'open'
    return 'excluded' if (tot-(N[0]-1)*(N[1]-1))%2 else 'allowed'
c=collections.Counter()
for l in open(sys.argv[1]):
    k,w,p,q=l.split(); c[(k,status(w,int(p),int(q)))]+=1
print(c)
