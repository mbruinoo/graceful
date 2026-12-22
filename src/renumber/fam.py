# families as nested leaf counts: B(k, sub...) = node with k leaves and the given branches
import sys
def B(k,*s): return "("+"".join(s)+"()"*k+")"
f=sys.argv[1]; r=lambda a,b: range(a,b)
if f=="A": # v: b leaves, x, c: b leaves
    for b in r(1,10): print(B(b,B(0,B(b))))
if f=="B": # v: a leaves ; w: r leaves ; c: s leaves
    n=int(sys.argv[2])
    for R in r(0,4):
        for s in r(1,n):
            a=n-3-R-s
            if a+1>=max(s+1,R+2): print(B(a,B(R,B(s))))
if f=="C": # v: a ; w: two stars s,t
    n=int(sys.argv[2])
    for s in r(1,n):
        for t in r(1,s+1):
            for R in r(0,2):
                a=n-4-R-s-t
                if a+1>=max(s+1,3+R): print(B(a,B(R,B(s),B(t))))
if f=="D": # v: a leaves, stars
    n=int(sys.argv[2])
    for s in r(1,n):
        for t in r(1,s+1):
            a=n-3-s-t
            if a+2>=s+1: print(B(a,B(s),B(t)))
