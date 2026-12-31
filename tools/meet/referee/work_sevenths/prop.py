from lib import *
S_=S()
bad=[];over=[]
for N in range(1,17):
    for q in range(N+1):
        r=N-q; n,E=endtree(0,q,r,0,0)
        ok,b,f=S_.solve(n,E,alpha(q,r),0)
        if not ok: bad.append(('a',q,r,alpha(q,r),b))
    print(N,len(bad),flush=True)
for s in range(1,31):
    n,E=endtree(0,0,0,s,0)
    ok,b,f=S_.solve(n,E,T(s),0)
    if not ok: bad.append(('T',s,T(s),b))
print("bad",bad)
for q,r,s in [(1,0,0),(0,1,0),(0,2,0),(0,0,2),(0,0,3),(1,1,0),(0,3,0)]:
    n,E=endtree(0,q,r,s,0); L=alpha(q,r)+T(s); print((q,r,s),L,S_.solve(n,E,L+1,0)[:2])
