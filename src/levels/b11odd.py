# (b,1,1): labellings with exactly one odd leaf from which y comes off alone; direct search with B's leaves filled in.
import sys, itertools
def check(edges,n,y,Y):
    L=sorted(abs(a-b) for a,b in edges)
    if L!=list(range(1,n)): return False
    d=abs(y-Y)
    return all(((min(e)<y<max(e))==(abs(e[0]-e[1])>d)) for e in edges if y not in e)
for b in range(1,int(sys.argv[1])):
    n=b+6; m=n-1; out=[]
    for B in range(max(0,m-5),m+1):
      for w in range(0,n):
        if w==B: continue
        for A in range(n):
          if A in(w,B): continue
          for Y in range(n):
            if Y in(w,B,A): continue
            if len({abs(B-w),abs(A-w),abs(Y-w)})<3 or not(w<A and w<Y and w<B): continue
            for a in range(n):
              if a in (w,B,A,Y): continue
              for y in range(Y):
                if y in(w,B,A,Y,a): continue
                rest=[q for q in range(n) if q not in(w,B,A,Y,a,y)]
                odd=(a>A)+sum(q>B for q in rest)
                if odd!=1: continue
                E=[(w,B),(w,A),(w,Y),(A,a),(Y,y)]+[(B,q) for q in rest]
                if check(E,n,y,Y): out.append((B-m,w,A,a,Y,y,"a odd" if a>A else "B-leaf odd"))
    print(b,len(out),out[:4])
