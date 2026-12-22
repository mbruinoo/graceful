# jrun.py DIR NMAX CORE : cores on 6..CORE nodes; adds leaves on w until a joint line appears on at most NMAX nodes (jt.cpp).  Writes DIR/joint.txt (core k0) and DIR/left.txt
import sys,subprocess; from lib import cores; D,nm,co=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
def grow(c,k):           # core with k leaves on w (a marked)
    t=c.replace('{}','{}'+'()'*(k-1)); from lib import parse,code; P,M=parse(t); return code(P,{M['[']:'[]',M['{']:'{}'})
al={c:n for n in range(6,co+1) for c in cores(n)}; print('cores',len(al)); k0={}
for n in range(6,nm+1):
    q={grow(c,n-m+1):c for c,m in al.items() if m<=n and c not in k0}; o=subprocess.run([D+'/jt',str(n)],input='\n'.join(q),capture_output=True,text=True).stdout.split()
    for t in o: k0[q[t]]=n-al[q[t]]+1
    print(n,'nodes: asked',len(q),'joint now',len(o),'left',sum(m<=n for m in al.values())-len(k0),flush=True)
open(D+'/joint.txt','w').write(''.join(f'{c} {k}\n' for c,k in k0.items())); open(D+'/left.txt','w').write(''.join(c+'\n' for c in al if c not in k0))
