# Pretty-print labellings found by "zero pairs" on D'(a,b,L) + extra legs at v (dlist.py ... J): w, centres, leaves, path, legs.
import sys,re
for line in open(sys.argv[1]):
    if 'labels' not in line: continue
    head,lab=line.split('->'); t=head.split(); v,N=int(t[0]),int(t[1]); E=list(map(int,t[2:]))
    E=list(zip(E[::2],E[1::2])); L=[int(x) for x in lab.split('labels:')[1].split()]
    deg=lambda c:[y for x,y in E if x==c]
    a=len(deg(1)); b=len(deg(2)); m=N-1
    path=[y for x,y in E if y>=3+a+b and y<=v]; legs=[(x,y) for x,y in E if x==v and y>v]
    print(f"m={m} a={a} b={b} L={len(path)} | w={L[0]} c1={L[1]}:{sorted(L[y] for y in deg(1))} c2={L[2]}:{sorted(L[y] for y in deg(2))} path={[L[p] for p in path]} legs={[(L[x],L[[yy for xx,yy in E if xx==x][0]]) for x,_ in legs]}")
