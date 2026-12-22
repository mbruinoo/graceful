# double.py N : doubling a leg q - p - y of 2 nodes in place (p, y -> k neighbouring copies each, copies matched in any way), every graceful line on at most N nodes.
# Split by: k, does L - p - y with the slots closed stay graceful ("clean"), degree of q.  First graceful result of each kind.
import sys; from itertools import permutations; from collections import Counter
D=Counter(); ex={}
def lines(n):
    def rec(l,E,p):
        if l==0: yield E; return
        for i in range(n-l):
            a,b=p[i],p[i+l]
            if a!=b: yield from rec(l-1,E+[(i,i+l)],[a if x==b else x for x in p])
    return rec(n-1,[],list(range(n)))
ok=lambda E:sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
for n in range(4,int(sys.argv[1])+1):
    for E in lines(n):
        nb=Counter(x for e in E for x in e)
        for y in range(n):
            if nb[y]!=1: continue
            p=[a+b-y for a,b in E if y in(a,b)][0]
            if nb[p]!=2: continue
            q=[a+b-p for a,b in E if p in(a,b) and y not in(a,b)][0]
            cl=ok([tuple(x-(x>p)-(x>y) for x in e) for e in E if p not in e])
            for k in (2,3,4):
                if k==4 and n>8: continue
                mv=lambda x:x+(k-1)*((x>p)+(x>y)); key=(k,'clean' if cl else 'not clean','deg q>=3' if nb[q]>2 else 'deg q<3'); D[key,'legs']+=1
                R=[(mv(a),mv(b)) for a,b in E if p not in(a,b)]+[(mv(q),mv(p)+i) for i in range(k)]
                if len({abs(a-b) for a,b in R})<len(R): continue
                for s in permutations(range(k)):
                    F=R+[(mv(p)+i,mv(y)+s[i]) for i in range(k)]
                    if ok(F): D[key,'graceful']+=1; ex.setdefault(key,(n,E,'q p y',q,p,y,'gives',F)); ex.setdefault(key+('q=v on 0',),(n,E,p,y,F)) if q==0 else 0
for a in sorted(D): print(a,D[a])
for a in ex: print(a,ex[a])
