# sample.py N COUNT LIMIT TRIES [t=half] KIND... : random branches, every slot the parity form of the balance rule allows is searched for with one.cpp; every line checked
import sys,random,subprocess,time,os
from collections import Counter
from big import cubic,parity,mk,gen,KINDS
n,c,L,T=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4];K=sys.argv[5:] or ['deg3','deg4','deg5']+list(KINDS)
for kind in K:
    I=[];X=[];t0=time.time()
    for i in range(c):
        r=random.Random(kind+str(n)+'s'+str(i));A,v=cubic(n,r,int(kind[3:])) if kind[:3]=='deg' else gen(kind,n,r);A=[list(x) for x in A]+[[v]];A[v].append(n);Tr=mk(A,n)
        o=Tr.order[1:];ix={u:j for j,u in enumerate(o)};p=[-1]+[ix[Tr.par[u]] for u in o[1:]];f=Tr.far[v];P=parity(Tr,v,0);X.append((p,f,P,max(map(len,A)),A,v,o))
        for t in range((f+1)//2):
            if P>>t&1: I.append('%d %d %d %s'%(i,n,t,' '.join(map(str,p[1:]))))
    out=subprocess.run([os.path.dirname(os.path.abspath(__file__))+'/out/one',L,T],input='\n'.join(I),capture_output=True,text=True).stdout.split('\n');S=[0]*c;no=[[] for _ in range(c)]
    for x in out:
        if not x: continue
        x=list(map(int,x.split()));i,t,ans=x[:3];p,f=X[i][:2]
        if ans==1:
            q=x[3:];assert q[0]==t and sorted(q[u]+q[p[u]] for u in range(1,n))==list(range(n-1)) and len({(q[u],0) for u in range(n)})<=n;S[i]|=1<<t|1<<(f-1-t)
        else: no[i].append((t,'none' if ans==0 else '?'))
    full=sum(S[i]==X[i][2] for i in range(c));al=sum(bin(x[2]).count('1') for x in X);w=Counter()
    for i in range(c):
        for t,a in no[i]: w[('end' if t==0 else 'middle' if 2*t==X[i][1]-1 else 'other')+' '+a]+=1
    from e2e import name
    ex=[(name(X[i][4],X[i][5],n),X[i][1],no[i][:4]) for i in range(c) if no[i]]
    print('%-11s n %d: %d of %d branches have every slot the balance rule allows; slots %.2f%%; not reached: %s; %.0fs'%(kind,n,full,c,100*sum(bin(s).count('1') for s in S)/al,dict(w),time.time()-t0),flush=True)
    if '-v' in os.environ.get('V',''): print(*ex[:12],sep='\n    ')
