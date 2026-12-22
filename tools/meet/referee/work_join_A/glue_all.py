# glue_all.py N : lemma 3, lemma 5 and the two remarks of section 4, exhaustively from the definitions.  Every line H with a throat and v on 0, every graceful line B, |H|+|B| <= N,
# every node q of H, every node b of B, B put in either way round.  Also: doubling a leg of 2 in place (section 6), every graceful line on at most N nodes, k = 2, 3.
import sys; from itertools import permutations; from collections import Counter
N=int(sys.argv[1])
def lines(n):
    r=[]
    def rec(l,E,p):
        if l==0: r.append(tuple(E)); return
        for i in range(n-l):
            a,b=p[i],p[i+l]
            if a!=b: rec(l-1,E+[(i,i+l)],[a if x==b else x for x in p])
    rec(n-1,[],list(range(n))); return r
Ls={n:lines(n) for n in range(1,N)}
throats=lambda E,n:[g for g in range(1,n) if all(a<g<=b for a,b in E)]
ok=lambda E:sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
C=Counter()
for h in range(1,N):
    for H in Ls[h]:
        for g in (throats(H,h) if h>1 else [1]):
            nb=Counter(x for e in H for x in e)
            even={0}; 
            for _ in range(h):
                for a,b in H:
                    if a in even: even|={c for e in H if b in e for c in e if c!=b}
            C['depth of v is not (even nodes) - 1']+=h>1 and g-1!=len(even)-1
            for p in (g-1,g):
                if h>2 and p<h and p and nb[p]==1 and (0,p) in H and nb[0]!=h-1: C['tip on v beside the throat, no star']+=1
            for m in range(1,N-h+1):
                for B in Ls[m]:
                    tb=throats(B,m) if m>1 else [0,1]
                    H2=[(a+m*(a>=g),b+m*(b>=g)) for a,b in H]; B2=[(a+g,b+g) for a,b in B]
                    for q in range(h):
                        left=q<g; t=g-1-q if left else q-g; q2=q+m*(q>=g)
                        for b in range(m):
                            beh=m-1-b if left else b; E=H2+B2+[(q2,b+g)]; C['cases']+=1
                            gr=ok(E)
                            if gr!=(t==beh): C['lemma 3 wrong']+=1
                            if gr:
                                far=[x for x in tb if (b>=x if left else b<x)] if m>1 else [1]
                                C['glued']+=1
                                if far and not throats(E,h+m): C['throat lost']+=1
                                if not far and throats(E,h+m): C['throat though b on the near side']+=1
print(dict(C))
D=Counter(); ex={}
for n in range(3,N+1):
    for E in (Ls[n] if n in Ls else lines(n)):
        nb=Counter(x for e in E for x in e)
        for y in range(n):
            if nb[y]!=1: continue
            p=[a+b-y for a,b in E if y in(a,b)][0]
            if nb[p]!=2: continue
            q=[a+b-p for a,b in E if p in(a,b) and y not in(a,b)][0]
            for k in (2,3):
                mv=lambda x:x+(k-1)*((x>p)+(x>y)); D[k,'lines']+=1
                R=[(mv(a),mv(b)) for a,b in E if p not in(a,b)]
                for s in permutations(range(k)):
                    F=R+[(mv(q),mv(p)+i) for i in range(k)]+[(mv(p)+i,mv(y)+s[i]) for i in range(k)]
                    if ok(F): D[k,'graceful']+=1; ex.setdefault(k,(E,'q',q,'p',p,'y',y,'result',F))
print(dict(D),ex)
