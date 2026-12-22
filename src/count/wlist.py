# W3 by sat.py for trees given on stdin (unmarked codes): python3 wlist.py sec part parts
import sys; from mono import parse,enc,nodes; from sat import solve
sec,i,k=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
for j,t in enumerate(sys.stdin.read().split()):
    if j%k!=i: continue
    x=parse(t); P=[q for q,_,d in nodes(x) if d and any(not c[1] for c in q[1])]; P.sort(key=lambda q:-len(q[1])); res='?'
    for q in P[:4]:
        a=[m for m,c in enumerate(q[1]) if not c[1]][0]; y=q[1].pop(a); q[0]=True; r=solve(enc(x),sec)[1]; q[0]=False; q[1].insert(a,y)
        if r=='YES': res=r; break
    print(len(t)//2,res,t,flush=True)
