# control for twostars.cpp: complete search on small n. python3 brute.py 13
import sys
def best(a,b):
    n=a+b+3
    for x in range((n+1)//2):
        for p in range(n):
            for q in range(n):
                if len({x,p,q})<3 or abs(x-p)==abs(x-q): continue
                ms=[m for m in range(n) if m not in(x,p,q)]
                def rec(i,used,k):
                    if i==len(ms): return k==a
                    m=ms[i]; d=abs(m-p); e=abs(m-q)
                    return (k<a and not used>>d&1 and rec(i+1,used|1<<d,k+1)) or (not used>>e&1 and i-k<b and rec(i+1,used|1<<e,k))
                if rec(0,1<<abs(x-p)|1<<abs(x-q),0): return x
    return None
for n in range(5,int(sys.argv[1])+1):
    r={(a,n-3-a):best(a,n-3-a) for a in range((n-2)//2,n-3)}
    w=max(r.values()); print(f"n={n} worst distance {w} at"+"".join(f" {a}+{b}" for (a,b),v in r.items() if v==w))
