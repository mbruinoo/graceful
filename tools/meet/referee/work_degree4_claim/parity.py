"""python3 -I parity.py FILE   FILE: output of 'whole N a'.  Which trees with no alpha-labelling are explained by the count mod 2
(Brinkmann et al. 2012, Thm 1.1): on each side all degrees have one parity, and n-1 edges with sums 0..n-2 give the wrong parity."""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rows import tree
from canon import canon
def parse(s):
    a=[]; st=[]; side=[]
    for c in s:
        if c=="(":
            a.append(0); side.append(len(st)%2)
            if st: a[st[-1]]+=1; a[-1]+=1
            st.append(len(a)-1)
        else: st.pop()
    return a,side
def wrong(a,side):
    m=len(a)-1; t=m*(m-1)//2
    for s in (0,1):
        d={a[v]%2 for v in range(len(a)) if side[v]==s}; h=side.count(s)
        if len(d)>1: return False
        if d=={1}: t+=h*(h-1)//2
    return t%2==1
c=collections.defaultdict(collections.Counter); rest=collections.defaultdict(list)
for l in open(sys.argv[1]):
    l=l.strip()
    if l.startswith("("):
        a,s=parse(l); n=len(a); p=wrong(a,s); c[n]["parity" if p else "other"]+=1; c[n]["at most 3 edges per node"]+=max(a)<=3
        if not p: rest[n].append(l)
for n in sorted(c): print(n,sum(c[n][k] for k in ("parity","other")),dict(c[n]))
# the parity family as words: spine nodes in turn from {e,0} and {a,c}, starting and ending with the first kind, leaf at both ends
def fam(N):
    out=collections.defaultdict(set)      # by tree, since one tree can have several words
    st=[(x,n) for x,n in (("e",3),("0",5))]    # cap + right end leaf counted
    while st:
        w,n=st.pop()
        if n>N: continue
        if w<=w[::-1]:
            # odd side: both end leaves, leaves of 0, the a/c spine nodes and the leaves on their branches
            h=2+sum({"e":0,"0":2,"a":2,"c":4}[ch] for ch in w); m=n-1
            if (m*(m-1)//2+h*(h-1)//2)%2: out[n].add(canon(*tree(w+"e",True)[:2]))
        for y,k in (("a",3),("c",5)):
            for x,j in (("e",1),("0",3)): st.append((w+y+x,n+k+j))
    return {n:len(x) for n,x in sorted(out.items())}
print("family by words:",fam(29))
for n in sorted(rest)[-2:]: print(n,*rest[n][:12],sep="\n  ")
