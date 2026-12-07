# Coordinator's check of the (L,2,2,2) rule from gridpieces/REPORT.md, written from the table only.
# m = L+6; short legs (m-2 -> a), (m-1 -> b), (m -> c); long leg zigzags high, low, high, ... over the remaining labels.
import sys
def build(L):
    m=L+6; p,r=divmod(m,3)
    ends={0:(2*p-2,2*p,2*p-3),1:(2*p-2,2*p,2*p-1),2:(2*p+1,2*p-2,2*p)}[r]
    short=[(m-2,ends[0]),(m-1,ends[1]),(m,ends[2])]
    used={x for s in short for x in s}
    rest=sorted(set(range(1,m+1))-used); leg=[]
    lo,hi=0,len(rest)-1
    while lo<=hi:
        leg.append(rest[hi]); hi-=1
        if lo<=hi: leg.append(rest[lo]); lo+=1
    return m,short,leg
def ok(L):
    m,short,leg=build(L)
    legs=[list(s) for s in short]+[leg]
    labs=[x for l in legs for x in l]
    if len(leg)!=L or sorted(labs)!=list(range(1,m+1)): return False
    lens=[]
    for l in legs:
        d=[l[0]]+[abs(l[i]-l[i-1]) for i in range(1,len(l))]
        if any(d[i]<=d[i+1] for i in range(len(d)-1)): return False
        lens+=d
    return sorted(lens)==list(range(1,m+1))
bad=[L for L in range(1,int(sys.argv[1])+1) if not ok(L)]
print("fails:",bad)
