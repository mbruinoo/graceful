"""python3 -I places.py ROWS: which places the last spine node takes, read off the start rows (T rows) only.
1. for all words of a given number of nodes: share with each place 0..5 found (a place not found may still exist);
2. the three kinds of words whose last place is forced mod 2 or mod 3 (DEG4.md section 6): every row must agree."""
import sys, collections
H=dict(zip("0123456789abcde",[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3),(1,),(2,),(3,),(0,),()]))
wt=lambda w:sum(1+sum(1+j for j in H[c]) for c in w)
D=collections.defaultdict(set)
for l in open(sys.argv[1]):
    t=l.split(None,5)
    if t[0]=="T": D[t[2]].add(int(t[3]))
C=collections.defaultdict(collections.Counter)
for w,s in D.items():
    n=wt(w)+1; C[n]["words"]+=1
    for q in range(6): C[n][q]+=q in s
    C[n]["all 0..5"]+=all(q in s for q in range(6))
for n in (14,15,16,17): print(n,"nodes, words",C[n]["words"],{q:"%.1f%%"%(100*C[n][q]/C[n]["words"]) for q in [*range(6),"all 0..5"]})
def degs(w):                     # sides: 0 = the side of the last spine node; degrees as in the finished tree (the last node gets one more edge)
    d=[[],[]]; m=len(w)
    for i,c in enumerate(w):
        s=(m-1-i)%2; d[s].append(2+len(H[c]))
        for j in H[c]: d[1-s].append(1+j); d[s]+=[1]*j
    d[m%2].append(1); return d    # the cap, a leaf
tot=collections.Counter()
for w,s in D.items():
    d=degs(w)
    for p in (2,3):
        r=[{x%p for x in y} for y in d]
        if len(r[0])==1 and len(r[1])==1:
            a,b=min(r[0]),min(r[1]); k,l=len(d[0]),len(d[1]); m=k+l-1
            # sum of edge sums: m(m-1)/2 = a k(k-1)/2 + b l(l-1)/2 - x (mod p), x = number of the last spine node counted from 0; its place from the top is k-1-x
            x=(a*(k*(k-1)//2)+b*(l*(l-1)//2)-m*(m-1)//2)%p; q=(k-1-x)%p
            if p==3: assert q==0                                                   # the closed forms of section 6
            elif all(c in "bd" for c in w): assert q==0
            else: assert set(w)<=set("e0ac") and q==sum(c in "ac" for c in w)%2
            for y in s: tot[p,"agree" if y%p==q else "WRONG"]+=1
            tot[p,"words"]+=1
print({f"mod {p}: {t}":v for (p,t),v in sorted(tot.items(),key=str)})
