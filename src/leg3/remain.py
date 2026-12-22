# which (T',v,p) are left when these are taken away while possible: leaves of p; leaves of v (not p) while deg v stays >= D; the last 3 nodes of a bare leg (p not among them).
# python3 remain.py n D
import sys; sys.path.insert(0,'../count'); from mono import parse
n,D=int(sys.argv[1]),int(sys.argv[2])
def leg(x):  # number of nodes if x is the top of a bare unmarked leg, else 0
    if x[0]: return 0
    if not x[1]: return 1
    if len(x[1])==1:
        k=leg(x[1][0]); return k+1 if k else 0
    return 0
def nodes(x):
    yield x
    for c in x[1]: yield from nodes(c)
def end3(x,dv): # some node with a leg of >= 3 as child: last 3 nodes can go (v must keep degree D)
    for u in nodes(x):
        for c in u[1]:
            k=leg(c)
            if k>3 or (k==3 and (u is not x or dv>D)): return True
    return False
tot=a=b=0
for l in open('../count/out/r%d'%n):
    t=l.split()
    if t[7]=='0' or int(t[2])<D: continue
    x=parse(t[6]); dv=len(x[1]); tot+=1; p=[u for u in nodes(x) if u[0]][0]
    lf=any(not c[1] for c in p[1]) or (dv>D and any(not c[1] and not c[0] for c in x[1]))
    if not lf:
        a+=1; b+= not end3(x,dv)
print('n %d deg v >= %d: cases %d, no free leaf %d (%.0f%%), and no bare leg of 3 to take off %d (%.0f%%)'%(n,D,tot,a,100*a/tot,b,100*b/tot))
