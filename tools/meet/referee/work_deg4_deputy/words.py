# python3 -I words.py ../../../../src/lobster/deg4   (word lists of DEG4.md section 6, lengths 1 to 5)
import sys,itertools,re; sys.path.insert(0,sys.argv[1]); from names import H
def cls(w,p):
    d=[[],[]]; m=len(w)
    for i,c in enumerate(w):
        s=(m-1-i)%2; d[s].append(2+len(H[c]))
        for j in H[c]: d[1-s].append(1+j); d[s]+=[1]*j
    d[m%2].append(1); return all(len({x%p for x in y})==1 for y in d)
alt=lambda w,a,b:all(c in (a,b)[i%2] for i,c in enumerate(w))
bad=0
for n in range(1,6):
    for w in map("".join,itertools.product(H,repeat=n)):
        p3=all(c in "039" for c in w) or alt(w,"e","4") or alt(w,"d","7")
        p2a=all(c in "bd" for c in w); p2b=alt(w,"e0","ac")
        if cls(w,3)!=p3: bad+=1; print("p3",w,cls(w,3)) if bad<8 else None
        if cls(w,2)!=(p2a or p2b): bad+=1; print("p2",w,cls(w,2)) if bad<16 else None
print("word lists, lengths 1-5: mismatches",bad)
