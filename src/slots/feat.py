import sys
from collections import Counter,defaultdict
def par(m):
    p=[];st=[-1]
    for ch in m:
        if ch=='(': p.append(st[-1]);st.append(len(p)-1)
        else: st.pop()
    return p
rows=[]
for l in open(sys.argv[1]):
    m,f,S,b,j=l.split();n=len(m)//2
    if n!=int(sys.argv[2]): continue
    f,S,j=int(f),int(S),int(j);a=(1<<f)-1;p=par(m);k=[0]*n;lv=[0]*n;dp=[0]*n
    for u in range(1,n): k[p[u]]+=1;dp[u]=dp[p[u]]+1
    for u in range(1,n):
        if not k[u]: lv[p[u]]+=1
    inner=sum(1 for u in range(n) if k[u]);g=n-f
    rows.append((m,f,g,S,inner,max(lv),k[0],max(dp),sum(k[u]==0 for u in range(1,n)),max(k[u]+(u>0) for u in range(n)),S==a,S==0,bin(a&~S).count('1')))
def tab(name,key):
    c=defaultdict(lambda:[0,0,0])
    for r in rows: x=c[key(r)];x[0]+=1;x[1]+=not r[10];x[2]+=r[11]
    print(name+': '+'  '.join('%s:%d/%d(%.0f%%)e%d'%(k,v[1],v[0],100*v[1]/v[0],v[2]) for k,v in sorted(c.items())))
tab('inner',lambda r:r[4]);tab('maxleaves',lambda r:r[5]);tab('degroot',lambda r:r[6]);tab('height',lambda r:r[7]);tab('maxdeg',lambda r:r[9]);tab('min(f,g)',lambda r:min(r[1],r[2]));tab('far',lambda r:r[1])
tab('gap |f-g|',lambda r:r[1]-r[2])
