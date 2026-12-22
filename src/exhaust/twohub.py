# twohub.py NMAX : number of graceful labellings of v(a leaves)-u-h(b leaves), u bare, v on 0, for all a+b+3 <= NMAX.  Slot of h and u tried, leaves dealt by a DP over the slots; own code, no tree search.
import sys
sys.setrecursionlimit(9999)
def count(a,b):
    N=a+b+2;tot=0
    for h in range(1,N+1):
        for u in range(1,N+1):
            if u==h or u==abs(h-u): continue
            S=[s for s in range(1,N+1) if s not in(h,u)];base=(1<<u)|(1<<abs(h-u))
            # largest unused length first: leaf of v on slot l, or leaf of h on h-l or h+l
            def go(l,used,slots,x,y):
                while l and used>>l&1: l-=1
                if not l: return x==0 and y==0
                c=0
                if x and slots>>l&1: c+=go(l-1,used,slots&~(1<<l),x-1,y)
                if y:
                    for s in (h-l,h+l):
                        if 0<s<=N and slots>>s&1: c+=go(l-1,used,slots&~(1<<s),x,y-1)
                return c
            tot+=go(N,base,sum(1<<s for s in S),a,b)
    return tot
if __name__=="__main__":
    for n in range(7,int(sys.argv[1])+1): print(n,"nodes: (a,b):count"," ".join("(%d,%d):%d"%(a,n-3-a,count(a,n-3-a)) for a in range(2,n-3)),flush=True)
