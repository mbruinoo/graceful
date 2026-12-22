# which ways of growing T' never lower I_p ?  python3 ops.py n add   (ops that add `add` nodes)
import sys; from collections import defaultdict; from mono import parse,enc,nodes
n,add=int(sys.argv[1]),int(sys.argv[2]); I={};
for m in (n,n+add):
    for l in open('out/r%d'%m):
        t=l.split()
        if int(t[7])>0 and int(t[2])>=3: I[t[6]]=int(t[13])
A={1:['()'],2:['()()','(())'],3:['()()()','(()())','((()))','(())()']}[add]
def kind(x,q,d,par): return 'v' if d==0 else 'p' if q[0] else 'leaf of v' if d==1 and not q[1] else 'child of v' if d==1 else 'leaf' if not q[1] else 'inner'
tot=defaultdict(int);bad=defaultdict(int);z=defaultdict(int);ex={}
def put(x,q,s,name,dv,i):
    k=len(q[1]); q[1].extend(parse('('+s+')')[1]); t=enc(x); del q[1][k:]
    j=I.get(t,0); a=(name,min(dv,5)); tot[a]+=1
    if j<i: 
        bad[a]+=1; r=j/i
        if a not in ex or r<ex[a][0]: ex[a]=(r,i,j,enc(x),t)
for s,i in list(I.items()):
    if len(s)!=2*n: continue
    x=parse(s);dv=len(x[1]);L=list(nodes(x)); v=L[0][0]; p=[q for q,_,_ in L if q[0]][0]
    for q,par,d in L:
        k=kind(x,q,d,par)
        for a in A: put(x,q,a,'%s at %s'%(a,k),dv,i)
        if add==2 and k not in 'vp':
            for w,nm in ((v,'v'),(p,'p')):
                w[1].append([False,[]]); put(x,q,'()','() at %s and () at %s'%(k,nm),dv,i); w[1].pop()
        if add==3 and k not in 'vp':
            for w,nm in ((v,'v'),(p,'p')):
                w[1]+=[[False,[]],[False,[]]]; put(x,q,'()','() at %s and ()() at %s'%(k,nm),dv,i); w[1].pop(); w[1].pop()
    # new node inserted on edges
    for q,par,d in L[1:]:
        if add==1:
            j=[id(c) for c in par[1]].index(id(q)); par[1][j]=[False,[q]]; put(x,p,'','subdivide edge above '+kind(x,q,d,par),dv,i); par[1][j]=q
for a in sorted(tot): print(n,add,a[0],'| deg v',a[1],'| cases',tot[a],'drops',bad[a],ex.get(a,''))
