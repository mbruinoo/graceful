import sys
sys.setrecursionlimit(10000)
def D(n,v):  # alpha places of vertex v in path n vertices; sums a_i+a_{i+1} all distinct 0..n-2
    A=(n+1)//2;B=n//2
    res=set()
    def rec(i,prev,ua,ub,us,pv):
        if i==n: res.add(pv);return
        S=A if i%2==0 else B
        u=ua if i%2==0 else ub
        for p in range(S):
            if u>>p&1: continue
            if i:
                s=p+prev
                if us>>s&1: continue
                us2=us|1<<s
            else: us2=us
            rec(i+1,p,ua|(1<<p if i%2==0 else 0),ub|(1<<p if i%2 else 0),us2,p if i==v else pv)
    rec(0,0,0,0,0,None); return res
for n in range(1,14):
    for v in range((n+1)//2):
        S=(n+1)//2 if v%2==0 else n//2
        d=D(n,v)
        miss=[p for p in range(S) if p not in d]
        if miss: print(n,'nodes; position',v+1,'side',S,'missing',miss)
