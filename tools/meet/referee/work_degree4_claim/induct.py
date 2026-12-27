"""The claim's OWN induction, re-implemented from its proof notes.  python3 -I induct.py rows.txt frontier.txt
Goal for a capped word W: last spine node at label 0; for W = d e^h (d in DD) labels 1,2,3,4 instead.  Words that are all e: zigzag."""
import sys, collections
R=collections.defaultdict(set); T=set()
for l in open(sys.argv[1]):
    k,a,w,b=l.split()[:4]
    if k=="B": R[w].add((int(a),int(b))); R[w[::-1]].add((int(b),int(a)))
    else: T.add((w,int(b)))
F=set(open(sys.argv[2]).read().split()); DD={"eb","0b","da","dc"}; BR={c:h for c,h in zip("0123456789abcd",["dd","da","db","dc","aa","ab","ac","bb","bc","cc","a","b","c","d"])}
def bare(p,m): return m==0 or m>=2*p+1 and not(p>0 and m==4*p+1)     # e^m has a row p -> p
def exc(w): return len(w)>=2 and w[:2] in DD and set(w[2:])<={"e"}
stat=collections.Counter(); open_=[]
def need(ok,what): 
    if not ok: open_.append(what)
# 1. the family, each port 1..4: tails 0..2p by hand rows, longer ones by adding e^(2p+1)
for d in DD:
    for p in range(1,5):
        for h in range(2*p+1): need((d+"e"*h,p) in T,("family",d,h,p))
# 2. frontier words: shape, and closed under taking the shorter suffix that starts with an ornament
for t in F:
    need(t[0]!="e" and t[-1]!="e",("shape",t)); s=t[1:].lstrip("e"); need(not s or s in F,("suffix not in list",t))
# contexts for the prefix V in front of letter x: "any" (0 at V and at V+one branch), "exc" (V = d e^h), or V in {e,0,d} where some V+branch is in DD
def ctxs(x): return ["any","exc"]+[v for v in "e0d" if len(BR[x])==2 and any(v+b in DD for b in BR[x])]
def starts(x,c):
    """(source, first letter of the block)"""
    s=[(p,x) for p in ((1,2,3,4) if c=="exc" else (0,))]
    if len(BR[x])==2: s+=[(0,BR[x][1-i]) for i in (0,1) if not(c in ("e","0","d") and c+BR[x][i] in DD)]
    return s
def direct(x,c,u):
    """capped V+u gets label 0, with u not in F"""
    if any((p,0) in R[y+u[1:]] for p,y in starts(x,c)): stat["direct row"]+=1; return True
    if c=="exc":
        for s in range(8):          # block on e^s u from the port of d e^(h-s); h < s by whole trees
            if any((p,0) in R["e"*s+u] for p in (1,2,3,4)) and all((d+"e"*h+u,0) in T for d in DD for h in range(s)): stat["look back %d"%s]+=1; return True
        return False
    if c!="any" and (c+u,0) in T: stat["whole tree"]+=1; return True
    return False
for x in BR:
    if x not in F:
        for c in ctxs(x): need(direct(x,c,x),("single",c,x))
# 3. e^m t for all m >= 1 (cap counted), t in F
rights={}
for t in F:
    r=[(j,p) for j in range(20) for (p,b) in R["e"*j+t] if b==0 and p>0]; rights[t]=r; need(r,("no right block",t))
    if not r: continue
    top=min(j+4*p+2 for j,p in r)
    for m in range(1,top):
        w="e"*(m-1)+t; stat["runs before a list word"]+=1
        need(any(m>=j and bare(p,m-j) for j,p in r) or (w,0) in T or exc(w),("run",m,t))
# 4. V x e^k t for all k >= 0, t in F, when x e^k t is not in F
lefts={}
for x in BR:
    for c in ctxs(x):
        L={(i,q) for a,y in starts(x,c) for i in range(20) for (p,q) in R[y+"e"*i] if p==a and q>0}
        if c in ("e","0","d"): L|={(i,q) for i in range(20) for q in range(1,5) if (c+x+"e"*i,q) in T}
        lefts[x,c]=L
        for t in F:
            J={(i+j,p) for i,p in L for j,q in rights[t] if p==q}; need(J,("no pair",c,x,t))
            if not J: continue
            for k in range(min(s+4*p+2 for s,p in J)):
                u=x+"e"*k+t; stat["gaps"]+=1
                if u in F or any(k>=s and bare(p,k-s) for s,p in J): continue
                need(direct(x,c,u),("gap",c,u))
print("list words",len(F),"rows",sum(map(len,R.values())),"trees",len(T)); print(dict(stat)); print("OPEN",len(open_),open_[:20])
