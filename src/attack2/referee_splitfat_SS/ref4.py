# sanity: top block at offset m for k legs of length 2 (labels/numbers m+1..m+N), brute force; then glue onto path deal of m edges
import sys
def topblock(m, lens):
    N = sum(lens); lo, hi = m+1, m+N; L = len(lens)
    tips=[0]*L; cnt=[0]*L; used=set(); legs=[[] for _ in lens]
    def rec(num):
        if num < lo: return True
        for i in range(L):
            if cnt[i]==lens[i]: continue
            if i>0 and lens[i]==lens[i-1] and cnt[i-1]==0 and cnt[i]==0: continue
            for s in (1,-1):
                if cnt[i]==0 and s==-1: continue
                y=tips[i]+s*num
                if y<lo or y>hi or y in used: continue
                o=tips[i]; tips[i]=y; cnt[i]+=1; used.add(y); legs[i].append(y)
                if rec(num-1): return True
                legs[i].pop(); used.discard(y); cnt[i]-=1; tips[i]=o
        return False
    # numbers go hi..lo
    def rec2(num):
        if num < lo: return True
        for i in range(L):
            if cnt[i]==lens[i]: continue
            if i>0 and lens[i]==lens[i-1] and cnt[i-1]==0 and cnt[i]==0: continue
            for s in (1,-1):
                if cnt[i]==0 and s==-1: continue
                y=tips[i]+s*num
                if cnt[i]==0: y=num  # first move up from 0: label = number
                if y<lo or y>hi or y in used: continue
                if cnt[i]==0 and s==-1: continue
                o=tips[i]; tips[i]=y; cnt[i]+=1; used.add(y); legs[i].append(y)
                if rec2(num-1): return True
                legs[i].pop(); used.discard(y); cnt[i]-=1; tips[i]=o
        return False
    return [list(l) for l in legs] if rec2(hi) else None
for m,k in [(2,6),(2,7),(2,5),(3,8)]:
    r = topblock(m,[2]*k); print("m=%d, %d legs of length 2: top block %s" % (m,k, "found" if r else "none"))
