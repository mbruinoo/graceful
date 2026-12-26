# Sorts missed pairs ("NONE v .. t .. word") by the cases of INNER2 section 1: reached by the free-neighbour cut (Lemma 1), (a) middle, (b) poor end.
import sys,re
from collections import Counter
def pre(w):
    P=[(0,0)]
    for i,c in enumerate(w):
        a,b=P[-1]; d=[a,b]; d[i&1]+=1; d[1-(i&1)]+=c=='1'; P.append(tuple(d))
    return P
def left(w,v,t): # largest beginning x0 with its last step on the right side and |x0|<=K ; returns (contains v, r(x0))
    P=pre(w); s=v&1; R=P[-1][s];O=P[-1][1-s];K=max(R,O); need=(1-s) if K==R else s
    c=max((c for c in range(1,len(w)) if (c-1)%2==need and sum(P[c])<=K),default=0); return v<c,P[c][s],sum(P[v]),R,K
C=Counter(); ex={}
for ln in sys.stdin:
    if not ln.startswith("NONE"): continue
    _,_,v,_,t,w=ln.split(); v=int(v);t=int(t); a=left(w,v,t); b=left(w[::-1],len(w)-1-v,t); n=sum(pre(w)[-1])
    if (a[0] and a[1]>t) or (b[0] and b[1]>t): k="Lemma 1"
    elif not a[0] and not b[0]: k="(a) middle"
    elif (a[0] and a[2]<=max(t,17)) or (b[0] and b[2]<=max(t,17)): k="(b) poor end"
    elif any(P[v][v&1]<=t<=sum(P[v])-1 for P,v,v0,rev in ((pre(w),v,v,0),(pre(w[::-1]),len(w)-1-v,v,1))): k="N on both sides of v"
    else: k="else"
    C[n,k]+=1
    if len(sys.argv)>1 and k==sys.argv[1]: print(v,t,w); continue
    ex.setdefault((n,k),(v,t,w))
if len(sys.argv)<2:
  for z in sorted(C): print(z,C[z],ex[z] if z[1]!="Lemma 1" else "")
