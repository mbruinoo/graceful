"""Smallest exchanges ('switches') that keep the set of numbers and the set of lengths, sides kept (alpha form).
leaf: rows (a_i ; b_i), length a_i+b_i. path: rows (a_i ; b_i, c_i), lengths a_i+b_i, b_i+c_i, c on a's side.
line: the same with Dumas's lengths |a-x|,|x-y| where x,y may change sides (graceful form).
A switch deals the same numbers out to the same a_i in another way. All numbers < R; all distinct."""
import sys, itertools as I
R=int(sys.argv[1])
def multis(rows): return sorted(rows)
def leaf(k):
    cnt=0;ex=None
    for a in I.combinations(range(R),k):
        for b in I.permutations(range(R),k):
            L=sorted(x+y for x,y in zip(a,b))
            if len(set(L))<k: continue
            for s in I.permutations(b):
                if s!=b and all(u!=v for u,v in zip(s,b)) and sorted(x+y for x,y in zip(a,s))==L: cnt+=1; ex=ex or (a,b,s)
    return cnt,ex
def path2(alpha):
    cnt=0;ex=None
    for a in I.combinations(range(R),2):
        if alpha:
            pool=[(b,c) for b in I.permutations(range(R),2) for c in I.permutations([z for z in range(R) if z not in a],2)]
            for b,c in pool:
                L=sorted([a[0]+b[0],b[0]+c[0],a[1]+b[1],b[1]+c[1]])
                if len(set(L))<4: continue
                for bb in (b,b[::-1]):
                    for cc in (c,c[::-1]):
                        if (bb,cc)!=(b,c) and sorted([a[0]+bb[0],bb[0]+cc[0],a[1]+bb[1],bb[1]+cc[1]])==L: cnt+=1; ex=ex or (a,b,c,bb,cc)
        else:
            for w in I.permutations([z for z in range(R) if z not in a],4):
                f=lambda w:sorted([abs(a[0]-w[0]),abs(w[0]-w[1]),abs(a[1]-w[2]),abs(w[2]-w[3])])
                L=f(w)
                if len(set(L))<4: continue
                for v in I.permutations(w):
                    if v!=w and f(v)==L: cnt+=1; ex=ex or (a,w,v)
    return cnt,ex
print("numbers below",R)
print("two leaves, alpha form:",leaf(2)); print("three leaves, alpha form:",leaf(3))
print("two hanging 2-paths, alpha form:",path2(True)); print("two hanging 2-paths, graceful form:",path2(False))
