# referee: (1) exhaustive alpha-labellings of three-leg spiders with centre on 0
# (2) six-block arithmetic with free cuts p=2k, q=2Q (the Observation of section 5)
import sys
def alpha_centre0(legs):
    n=1+sum(legs); nodes=[(None,0)]
    for L in legs:
        prev=0
        for j in range(L): nodes.append((prev,(j+1)&1)); prev=len(nodes)-1
    sz=[sum(1 for _,c in nodes if c==0), sum(1 for _,c in nodes if c==1)]
    # colour 0 (centre's) takes labels 0..sz0-1, the other colour sz0..n-1
    lab=[0]*n; used={0}; d=set()
    def go(i):
        if i==n: return True
        par,col=nodes[i]
        for v in (range(sz[0]) if col==0 else range(sz[0],n)):
            x=abs(v-lab[par])
            if v in used or x in d: continue
            used.add(v); d.add(x); lab[i]=v
            if go(i+1): return True
            used.discard(v); d.discard(x)
        return False
    return go(1)
for t in ([] if "free" in sys.argv else [(2,2,2),(3,3,3),(3,4,4),(4,4,4),(4,4,5),(4,4,6),(5,5,5),(6,6,6),(1,1,1),(2,3,4)]):
    print(t, alpha_centre0(t), flush=True)
def h(n): return n//2
def ok(n,s): return n>=1 and 0<=s<=h(n-1) and not (n%4==1 and n>1 and 4*s==n-1)
def free(a,b,c):
    al,be,bp,ga=h(a),h(b),(b+1)//2,(c+1)//2
    for Q in range(1,(b+1)//2):
        if not ok(b-2*Q,bp-1-al): continue
        for k in range(1,(c+1)//2):
            y=ga+2*Q-1-al-be
            if ok(2*k,y) and ok(c-2*k,y-Q) and ok(2*Q,bp+ga-1-al-k): return True
    return False
tot=bad=0; gap={}
for a in range(1,81):
    for b in range(a,2*a+1):
        for c in range(b,2*a+1):
            m=min(b-a,c-b,2*a-c)
            r=free(a,b,c)
            if m>=3: tot+=1; bad+=not r
            else: gap[m]=gap.get(m,0)+(not r)
print("gaps>=3:",tot,"fail",bad,"; fails with min gap 0,1,2:",gap)
