# legs.py M : bare leg of m nodes as the block B, first node b on slot t (w on the far side of slot m-1): depths t for which some graceful line of the path lets the END of the leg come off alone, on a slot > t
import sys; sys.setrecursionlimit(10000)
def ok(m,t):
    x=[t]; used=1<<t; L=0
    def go(used,L):
        if len(x)==m:
            y=x[-1]; d=abs(y-x[-2]); return y>t and all((abs(a-b)>d)==(min(a,b)<y<max(a,b)) for a,b in zip(x[:-2],x[1:-1]))
        u=x[-1]
        for s in range(m):
            l=abs(s-u)
            if not used>>s&1 and not L>>l&1:
                x.append(s)
                if go(used|1<<s,L|1<<l): return True
                x.pop()
        return False
    return go(used,0)
for m in range(2,int(sys.argv[1])+1): print('leg of',m,'nodes: t =',*[t for t in range(m) if ok(m,t)],'| not:',*[t for t in range(m) if not ok(m,t)] ,flush=True)
