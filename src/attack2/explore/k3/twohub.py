# Two-hub end game after the natural opening: hubs at p=1 and q=k+3; free labels [2,k+2] U [k+4,R], R=2M+2-k;
# lengths needed exactly 1..N, N=R-2. Find all assignments ignoring the per-hub leaf counts; report |A| (leaves on p).
import sys
def solve(k,R):
    q=k+3; N=R-2; free=[x for x in range(2,R+1) if x!=q]
    out=[]; used=set(); A=[]
    def rec(L):
        if L==0: out.append(sorted(A)); return
        # who can realise length L with a free label
        for x,h in ((1+L,'p'),(q+L,'q'),(q-L,'q')):
            if x in free and x not in used and x!=q and x>=2:
                used.add(x); 
                if h=='p': A.append(x)
                rec(L-1)
                used.discard(x)
                if h=='p': A.pop()
    rec(N); return out
for M in range(1,int(sys.argv[1])+1):
    for k in range(0,M):
        R=2*M+2-k
        sols=solve(k,R)
        good=[a for a in sols if len(a)==M-k]
        print(f'M={M} k={k} R={R}: {len(sols)} assignments, |A| values {sorted(set(len(a) for a in sols))}, need {M-k}, good {len(good)}', good[:2])
