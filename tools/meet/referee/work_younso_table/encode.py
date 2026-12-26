"""Do words over 0,L,P,C give exactly the lobsters of largest degree <= 3?  Two separate lists for each n <= N (argument):
(1) trees from words; (2) all trees with degree <= 3 grown leaf by leaf, kept if some path is within 2 of every node."""
import sys
from check import tree
from encode_canon import canon,toadj
def lobster(adj):       # delete leaves twice; what is left must be a path (or nothing)
    alive=set(range(len(adj)))
    for _ in range(2): alive-={v for v in alive if sum(u in alive for u in adj[v])<=1}
    return all(sum(u in alive for u in adj[v])<=2 for v in alive)
N=int(sys.argv[1]); wt={"0":1,"L":2,"P":3,"C":4}; W={n:set() for n in range(3,N+1)}
st=[("",2)]
while st:
    w,n=st.pop()
    if w: W[n].add(canon(toadj(*tree(w,1,1))))
    st+=[(w+c,n+k) for c,k in wt.items() if n+k<=N]
cur={canon(a):a for a in [[[1],[0]]]}; tot=2; tall=2
for n in range(3,N+1):
    nx={}
    for a in cur.values():
        for v in range(n-1):
            if len(a[v])<3:
                b=[list(x) for x in a]+[[v]]; b[v].append(n-1); nx.setdefault(canon(b),b)
    cur=nx; L={c for c,a in cur.items() if lobster(a)}; tot+=len(L); tall+=len(cur)
    print(n,"degree<=3 trees",len(cur),"lobsters",len(L),"from words",len(W[n]),"same" if L==W[n] else "DIFFERENT")
print("through order",N,"trees",tall,"lobsters",tot,"(orders 1 and 2 counted)")
