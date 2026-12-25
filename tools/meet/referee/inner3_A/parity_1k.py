"""Does 1^k (k spine nodes, each with one leaf) carry a parity rule at its two ends? Every alpha-labelling, from the definition. p, q = places of the first and last spine node on their own sides."""
def run(k):
    A=k; B=k                                   # both sides have k nodes
    seen=set(); low=[None]*k; 
    # spine i is on side i%2 with label s_i, its leaf on the other side
    def rec(i,prev,used,d):
        if i==k: seen.add((sp[0],sp[-1])); return
        for x in range(k):
            if used[i%2]>>x&1: continue
            dd=d
            if i:
                l=(k+x-prev) if i%2 else (k+prev-x)
                if dd>>l&1: continue
                dd|=1<<l
            for y in range(k):
                if used[1-i%2]>>y&1: continue
                l=(k+y-x) if i%2==0 else (k+x-y)
                if dd>>l&1: continue
                u=list(used); u[i%2]|=1<<x; u[1-i%2]|=1<<y; sp.append(x); rec(i+1,x,u,dd|1<<l); sp.pop()
    sp=[]; rec(0,0,[0,0],0); return seen
for k in range(1,8):
    s=run(k); print("k",k,"end pairs",len(s),"of",k*k,"parities of p+q met:",sorted({(p+q)%2 for p,q in s}))
