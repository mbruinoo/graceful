# Candidate explicit graceful path P_n with an end at label r (0<=r<n):
# spiral r, r+1, r-1, r+2, r-2, ... (lengths 1,2,3,...) while both sides fit, then continue the spiral
# one-sidedly is impossible, so instead: test "zigzag of [0,n-1] read from r" variants by brute check.
import sys
def ok(p,n): return sorted(p)==list(range(n)) and sorted(abs(a-b) for a,b in zip(p,p[1:]))==list(range(1,n))
def cand(n,r):
    # if r <= (n-1)/2: path = r, r+1? ... try: inner spiral around r until it covers [0, 2r] or [0,2r+1], then
    # jump outward zigzag over the rest: lengths continue increasing.
    p=[r]; lo=hi=r; d=1
    while True:
        last=p[-1]
        # spiral step: alternate up/down with increasing length d
        nxt=last+d if (len(p)%2==1) else last-d
        if 0<=nxt<n and nxt not in p: p.append(nxt); d+=1; continue
        break
    # now continue with increasing lengths d, d+1, ... going to the unused side alternately as a zigzag "outward"
    while len(p)<n:
        last=p[-1]; found=False
        for nxt in (last+d,last-d):
            if 0<=nxt<n and nxt not in p: p.append(nxt); d+=1; found=True; break
        if not found: return None
    return p
bad=[]
for n in range(1,int(sys.argv[1])+1):
    for r in range(n):
        p=cand(n,r)
        if p is None or not ok(p,n):
            q=cand(n,n-1-r)
            if q is None or not ok(q,n): bad.append((n,r))
print('fails:',bad[:30],len(bad))
