# Coordinator's check of the odd-k rule as reconstructed by referee AR: k odd, M = L+k = 3q+1, m = L+2k,
# short legs 0 -> m-(2r mod k) -> 2q+(k+1)/2-r for r = 0..k-1, long leg zigzags low/high over the other labels 1..M
# (first label is the highest, since the centre 0 is the low end).
import sys
def ok(L,k):
    M=L+k; m=L+2*k; q=(M-1)//3
    short=[[m-(2*r)%k, 2*q+(k+1)//2-r] for r in range(k)]
    used={x for s in short for x in s}
    rest=sorted(set(range(1,m+1))-used); leg=[]; lo,hi=0,len(rest)-1
    while lo<=hi:
        leg.append(rest[hi]); hi-=1
        if lo<=hi: leg.append(rest[lo]); lo+=1
    legs=short+[leg]; labs=[x for l in legs for x in l]
    if len(used)!=2*k or min(used)<1 or sorted(labs)!=list(range(1,m+1)): return False
    lens=[]
    for l in legs:
        d=[l[0]]+[abs(l[i]-l[i-1]) for i in range(1,len(l))]
        if any(d[i]<=d[i+1] for i in range(len(d)-1)): return False
        lens+=d
    return sorted(lens)==list(range(1,m+1))
K=int(sys.argv[1]); LM=int(sys.argv[2]); bad=[]; n=0
for k in range(1,K+1,2):
    for L in range(1,LM+1):
        if (L+k)%3!=1: continue
        n+=1
        if ok(L,k)!=(L>=(k-1)//2): bad.append((k,L))
print("cases",n,"disagreements with 'valid iff L >= (k-1)/2':",bad[:20])
