# corol.py DIR N: the corollary of section 2, read with leaf classes of (L, v) (symmetries that may move w), against P(T, v).
# Lists every (L, v), throat line, w beside the throat such that all classes of (L, v) are served without w, and H with P(H, w); reports glued trees T that have no P line with v on slot 0.
# Also counts gluings where only the glued line itself misses a class.
import sys
from cover import rooted,parse,enc
def lines(m):
    out=[]
    def go(d,p,E):
        if d==0:out.append(E);return
        for a in range(m-d):
            if p[a]!=p[a+d]:go(d-1,[p[a+d] if x==p[a] else x for x in p],E+[(a,a+d)])
    go(m-1,list(range(m)),[]);return out
def adj(E,m):
    A=[[] for _ in range(m)]
    for a,b in E:A[a].append(b);A[b].append(a)
    return A
def off(E,m,S):
    f=lambda s:s-sum(x<s for x in S)
    return sorted(f(b)-f(a) for a,b in E if a not in S and b not in S)==list(range(1,m-len(S)))
def names(A,w=None):
    e=lambda x,p:('W' if x==w else '')+'('+''.join(sorted(e(y,x) for y in A[x] if y!=p))+')'
    nm={}
    def go(x,p,s):
        nm[x]=s+'/'+e(x,p)
        for y in A[x]:
            if y!=p:go(y,x,nm[x])
    go(0,-1,'');return nm
def served(E,m,A,nm,w):
    lf=[x for x in range(1,m) if len(A[x])==1 and x!=w];one=[x for x in lf if off(E,m,(x,))];g={nm[x] for x in one};r=[x for x in lf if x not in one]
    for i,x in enumerate(r):
        for y in r[:i]:
            if off(E,m,(x,y)):g|={nm[x],nm[y]}
    return g>={nm[x] for x in lf}
def run():
  N=int(sys.argv[2]);bad={};P={}
  for n in range(2,N+1):
    if n>=5:
        for l in open(f'{sys.argv[1]}/t{n}'):
            q=l.split()
            if int(q[4]):P.setdefault(n,[]).append(q[0])
    else:P[n]=[]
  for n in range(2,5):
    for E in lines(n):
        A=adj(E,n);nm=names(A)
        if served(E,n,A,nm,-1):P[n].append(enc(A,0))
  S={n:set(P[n]) for n in P};cnt=line=0
  for m in range(3,N):
    seen=set()
    for E in lines(m):
        g=[b for a,b in E if b-a==1][0]
        if not all(a<g<=b for a,b in E):continue
        A=adj(E,m);n0=names(A)
        for w in (g-1,g):
            if w==0 or not served(E,m,A,n0,w):continue
            if served(E,m,A,names(A,w),w):continue
            line+=1
            for r in range(1,N-m+1):
                for h in S[r+1]:
                    HA=parse(h);base=m-1;G=[list(x) for x in A]+[[] for _ in range(r)]
                    for x in range(r+1):
                        for y in HA[x]:
                            G[w if x==0 else base+x].append(w if y==0 else base+y)
                    t=enc(G,0);cnt+=1
                    if t not in S[m+r]:bad.setdefault((m+r),{}).setdefault(t,(m,r,w,E))
  print('throat lines that serve all classes of (L,v) but not all of (L,v,w):',line,'; gluings',cnt,'; glued (T,v) without P:',{k:len(b) for k,b in bad.items()})
  for k in sorted(bad)[:2]:
      for t,x in list(bad[k].items())[:3]:print(k,t,x)
if __name__=='__main__':run()
