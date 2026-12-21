# famB.py BMAX: section 3 lines L_b of F(2;1,b); every claim of the writeup, and the referee's repair: L - x = K_b, (L - pair) - x = K_(b-2),
# in K_b every B-leaf but two (b even) / every B-leaf (b odd) peels alone in any order, down to one fixed line.
import sys, itertools, random
def ok(n,E): return sorted(abs(a-b) for a,b in E)==list(range(1,n))
def cut(n,E,S): f=lambda s:s-sum(q<s for q in S); return n-len(S),sorted(tuple(sorted((f(a),f(b)))) for a,b in E if a not in S and b not in S)
def L(b):
    if b%2==0: h=(b+6)//2; n=2*h+1; c,B,A,x,s1,s2=2*h,2*h-2,2,h,2*h-1,2*h-4; p=(3,h+1)
    else: h=(b+7)//2; n=2*h; c,B,A,x,s1,s2=2*h-2,2*h-3,1,h-1,2*h-1,2*h-4; p=(2,h)
    E=[(0,c),(0,s1),(0,s2),(A,c),(B,c),(A,x)]; u={0,c,B,A,x,s1,s2}; return n,sorted(tuple(sorted(e)) for e in E+[(B,s) for s in range(n) if s not in u]),x,B,p
def K(b):
    if b%2==0: h=(b+6)//2; n=2*h; c,B,A,s1,s2=2*h-1,2*h-3,2,2*h-2,2*h-5
    else: h=(b+7)//2; n=2*h-1; c,B,A,s1,s2=2*h-3,2*h-4,1,2*h-2,2*h-5
    E=[(0,c),(0,s1),(0,s2),(A,c),(B,c)]; u={0,c,B,A,s1,s2}; return n,sorted(tuple(sorted(e)) for e in E+[(B,s) for s in range(n) if s not in u]),B
def leaves(n,E):
    d=[0]*n
    for a,b in E: d[a]+=1; d[b]+=1
    return [s for s in range(1,n) if d[s]==1]
def down(n,E):   # peel to one edge, slot 0 fixed; true pairs only
    if n==2: return []
    lf=leaves(n,E); one=[y for y in lf if ok(*cut(n,E,(y,)))]
    for S in [(y,) for y in one]+[t for t in itertools.combinations([y for y in lf if y not in one],2) if ok(*cut(n,E,t))]:
        d=down(*cut(n,E,S))
        if d is not None: return [(S,cut(n,E,S)[1])]+d
bad=0
for b in [3,5]+list(range(6,int(sys.argv[1])+1)):
    n,E,x,B,p=L(b); t=[]; t.append(n==b+7 and ok(n,E)); m,F=cut(n,E,(x,)); t.append(ok(m,F) and (m,F)==K(b)[:2])
    j,J=cut(n,E,p); t.append(ok(j,J)); t.append(all((min(q,B),max(q,B)) in E for q in p)); t.append(not ok(*cut(n,E,p[:1])) and not ok(*cut(n,E,p[1:])))
    x2=x-sum(q<x for q in p); t.append(ok(*cut(j,J,(x2,))) and cut(j,J,(x2,))==K(b-2)[:2])
    n,E,B=K(b); bl=[s for e in E if B in e for s in e if s!=B and s!=n-1 and s in leaves(n,E)]
    if b%2==0: bl=[s for s in bl if 3<=s<=n-6]
    t.append(len(bl)==(b-2 if b%2==0 else b)); random.seed(b)
    while bl:
        s=random.choice(bl); n,E=cut(n,E,(s,)); t.append(ok(n,E)); bl=[q-(q>s) for q in bl if q!=s]
    t.append((n,E)==((8,[(0,3),(0,6),(0,7),(1,5),(2,7),(4,5),(5,7)]) if b%2==0 else (6,[(0,2),(0,4),(0,5),(1,4),(3,4)])))
    if b in(5,6): print('base for b','even' if b%2==0 else 'odd',n,E,'chain down',down(n,E))
    if not all(t): bad+=1; print('b',b,t)
print('bad',bad)
