# all graceful labellings of P_n: which label can each vertex NOT have; compare with the survey's sentence
import sys
def run(n):
    can=[set() for _ in range(n)]
    lab=[0]*n; ul=[False]*n; ud=[False]*n
    def ext(p):
        if p==n:
            for v in range(n): can[v].add(lab[v])
            return
        for x in range(n):
            if ul[x]: continue
            if p:
                d=abs(x-lab[p-1])
                if ud[d]: continue
                ud[d]=True
            ul[x]=True; lab[p]=x; ext(p+1); ul[x]=False
            if p: ud[d]=False
    ext(0)
    out=[]
    for v in range(n):
        miss=set(range(n))-can[v]
        # survey: only failures are n=3 mod 4 or n=1 mod 12, v in smaller part (odd places for odd n), i=(n-1)/2
        exp=set()
        if (n%4==3 or n%12==1) and n%2==1 and v%2==1: exp={(n-1)//2}
        if miss!=exp: out.append((v,sorted(miss),sorted(exp)))
    return out
for n in range(2,int(sys.argv[1])+1):
    print(n, run(n) or "agrees", flush=True)
