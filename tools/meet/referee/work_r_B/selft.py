# selft.py DIR : find.cpp against the exact table of r.cpp, every row with T' on 8 to 11 nodes (LINE <-> count > 0, NONE <-> 0).
import subprocess,sys; from lib import parse
O=sys.argv[1]+'/'; w={}
for n in (8,9,10,11):
    for l in open(O+f't{n}'):
        t,d,lf,mo,I=l.split(); P,M=parse(t); P.append(M['[']); C=[[] for _ in P]; [C[P[i]].append(i) for i in range(1,len(P))]
        def g(u): return '[]' if u==len(P)-1 else '('+''.join(map(g,C[u]))+')'
        w[g(0)]=int(I)>0
o=dict(l.split()[:2] for l in subprocess.run([O+'find'],input='\n'.join(w),capture_output=True,text=True).stdout.splitlines()); s=list(w)
print('self-test',len(w),'skipped',len(w)-len(s),'agree',sum(o[t]==('LINE' if w[t] else 'NONE') for t in s),'NONE',sum(o[t]=='NONE' for t in s))
