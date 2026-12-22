# hardlook.py FILE K: K random stored P lines of the hard shape (every branch of v has 3 or more nodes, 3 or more branches) against K others of the same size with v of the same kind of degree (3, 4, 5): where things sit
import sys,random
from collections import defaultdict
random.seed(1);A=[];B=[]
def tree(s):
    par=[];st=[]
    for c in s:
        if c=='(': par.append(st[-1] if st else -1);st.append(len(par)-1)
        else: st.pop()
    return par
L=open(sys.argv[1]).read().split('\n');random.shuffle(L);K=int(sys.argv[2])
for l in L:
    w=l.split()
    if 'FOUND' not in w: continue
    par=tree(w[0]);p=list(map(int,w[w.index('FOUND')+1:]));m=len(par);sz=[1]*m
    for i in range(m-1,0,-1): sz[par[i]]+=sz[i]
    nb=[i for i in range(1,m) if par[i]==0]
    if not 3<=len(nb)<=5: continue
    (A if min(sz[i] for i in nb)>=3 else B).append((par,p,sz,nb))
    if len(A)>=K and len(B)>=K: break
def look(X):
    S=defaultdict(float)
    for par,p,sz,nb in X:
        m=len(par);dep=[0]*m
        for i in range(1,m): dep[i]=dep[par[i]]+1
        br=[tuple(sorted((p[i],p[par[i]]))) for i in range(1,m)]
        miss=min(sum(not(a<=g<b) for a,b in br) for g in range(m-1));pi={p[i]:abs(p[i]-p[par[i]]) for i in range(1,m)}
        S['mean slot of a neighbour of v, share of m-1']+=sum(p[i] for i in nb)/len(nb)/(m-1)
        S['nearest neighbour of v, share of m-1']+=min(p[i] for i in nb)/(m-1)
        S['mean slot of depth-2 nodes']+=(lambda z:sum(z)/max(1,len(z)))([p[i]/(m-1) for i in range(m) if dep[i]==2])
        S['mean slot of depth-3 nodes']+=(lambda z:sum(z)/max(1,len(z)))([p[i]/(m-1) for i in range(m) if dep[i]==3] or [0.5])
        S['brackets that miss the best gap']+=miss
        S['slot m-2 on v']+=any(p[i]==m-2 for i in nb)
        S['fixed points of pi beyond v\'s own']+=sum(k==v for k,v in pi.items())-len(nb)
        seen=set();mc=0;nc=0
        for a in pi:
            if a in seen: continue
            q=a;l=0
            while q not in seen: seen.add(q);q=pi[q];l+=1
            mc=max(mc,l);nc+=1
        S['longest cycle of pi']+=mc;S['number of cycles of pi']+=nc
        x,y=[(a,b) for a,b in br if b-a==1][0];lf=[p[i] for i in range(1,m) if i not in par];S['shortest bracket ends in a leaf']+=x in lf or y in lf
        # which branch holds the longest brackets
        def top(i):
            while par[i]!=0: i=par[i]
            return i
        by=defaultdict(list)
        for i in range(1,m): by[top(i)].append(pi[p[i]])
        S['spread between branches of the mean bracket length']+=(max(sum(z)/len(z) for z in by.values())-min(sum(z)/len(z) for z in by.values()))/(m-1)
    return {k:v/len(X) for k,v in S.items()}
a,b=look(A),look(B);print(len(A),'hard',len(B),'other')
for k in a: print(f'{k:55s} hard {a[k]:.3f}  other {b[k]:.3f}')
