# cmpun.py A B : compare two lists of pairs without a cut (cuts.cpp, fill.cpp) up to mirror image
import sys
def canon(l):
    w,k=l.split(); k=int(k); L=len(w); r=w[::-1]; lf=k>=L
    s=[i for i in range(L) if w[i]=='1'][k-L] if lf else k
    return min((w,s,lf),(r,L-1-s,lf))
A,B=({canon(l) for l in open(f)} for f in sys.argv[1:3])
print(len(A),len(B),"only in first",len(A-B),"only in second",len(B-A)); print(sorted(A-B)[:3],sorted(B-A)[:3])
