"""supply.py [trees per size]: random labelled trees; the largest share of nodes that equal pieces of s nodes can cover beside ONE root piece,
over all places of the root piece. Labelling conditions ignored, so this is an upper bound. 'all' = no root piece needed."""
import random,sys
def prufer(n,R):
    P=[R.randrange(n) for _ in range(n-2)];d=[1]*n
    for x in P:d[x]+=1
    import heapq
    h=[i for i in range(n) if d[i]==1];heapq.heapify(h);a=[[] for _ in range(n)]
    for x in P:
        l=heapq.heappop(h);a[l].append(x);a[x].append(l);d[x]-=1
        if d[x]==1:heapq.heappush(h,x)
    x,y=heapq.heappop(h),heapq.heappop(h);a[x].append(y);a[y].append(x);return a
def best(a,s):
    n=len(a);sys.setrecursionlimit(10000);b=0
    for v in range(n):
        o=[v];p={v:-1}
        for u in o:
            for w in a[u]:
                if w!=p[u]:p[w]=u;o.append(w)
        size={};rest={};ok={}
        for u in reversed(o):      # rest: nodes of the piece still open at u; ok: everything below u can be cut exactly
            k=[w for w in a[u] if w!=p[u]];size[u]=1+sum(size[w] for w in k);ok[u]=all(ok[w] for w in k);rest[u]=1+sum(rest[w] for w in k if rest[w]<s)
            if rest[u]>s: ok[u]=False
        R=0;st=[v]
        while st:
            u=st.pop();R+=1
            for w in a[u]:
                if w!=p[u] and not(ok[w] and rest[w]==s): st.append(w)
        if ok[v] and rest[v]==s: return n
        b=max(b,n-R)
    return b
T=int(sys.argv[1]) if len(sys.argv)>1 else 60;R=random.Random(1)
for n in (24,48,96,192):
    tr=[prufer(n,R) for _ in range(T)];row=[];bs=[0]*T
    for s in (2,3,4,6,8,12,16):
        c=[best(a,s) for a in tr];bs=[max(x,y) for x,y in zip(bs,c)];row.append("s=%d %.0f%% (all %d)"%(s,100*sum(c)/n/T,sum(x==n for x in c)))
    print("n",n,"trees",T," | ".join(row)," | best s: %.0f%%"%(100*sum(bs)/n/T),flush=True)
