# layer.py KIND N COUNT SEED c|d: rooted trees "v layer edges", two spares on v; layer = one leaf of every leaf-bearing dot (c) or all leaves (d), v's own leaves apart
import subprocess, sys, os
kind,N,C,S,md=sys.argv[1:]; here=os.path.dirname(os.path.abspath(__file__))
for l in subprocess.run([sys.executable,here+'/../whyend/rgen.py',kind,N,C,S,'last','2'],capture_output=True,text=True).stdout.splitlines():
    f=l.split(); v=int(f[0]); A={}
    for e in f[2:]: a,b=map(int,e.split('-')); A.setdefault(a,[]).append(b); A.setdefault(b,[]).append(a)
    G={}
    for y in A:
        if len(A[y])==1 and y!=v and A[y][0]!=v: G.setdefault(A[y][0],[]).append(y)
    print(v,','.join(str(y) for w in G for y in (G[w][:1] if md=='c' else G[w])),*f[2:])
