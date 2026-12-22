"""(1) the bound-6 certificate of cycle_A at 513 nodes and the three-leg certificates of cycle_B, exact whole numbers;
(2) is the relaxation really a relaxation: its value never exceeds (fewest leaves) - 2 over all graceful lines, n <= 11."""
import json,glob,subprocess,re,sys
import numpy as np
def heavy(k,N,a,b):
    NEG=-10**14; bb=np.append(b,NEG); c=np.arange(1,N+1); u=c[:,None]+c; d=c[:,None]-c
    W=np.array(a)[:,None]+np.maximum(bb[np.where(u<=N,u,N+1)],bb[np.where(d>=0,d,N+1)]); X=W.copy(); m=np.diag(X).max()
    for _ in range(k-1): X=np.stack([(X+W[:,j][None,:]).max(1) for j in range(N)],1); m=max(m,np.diag(X).max())
    return int(m)
z=json.load(open("../work_cycle_A/cert/k6_n513.json")); a,b=z["a"],z["b"]
print("bound",z["k"],"nodes",z["N"]+1,"heaviest",heavy(z["k"],z["N"],a,b),"total",sum(a)+sum(b)+b[0],"weights b in",min(b),max(b),"S",z["S"],flush=True)
for f in sorted(glob.glob("../work_cycle_B/certs/*_v3_*.txt")):
    L=open(f).read().split("\n"); k,r,N=map(int,L[0].split()); a=[-int(x) for x in L[1].split()]; b=[-int(x) for x in L[2].split()]
    print("bound",k,"deg v",r,"nodes",N+1,"heaviest",heavy(k,N,a,b),"total",sum(a)+sum(b)+(r-1)*b[0],"largest b",max(b))
for n in range(5,12):
    s=subprocess.run([sys.argv[1],"all",str(n)],capture_output=True,text=True).stdout; ml={int(x):int(y) for x,y in re.findall(r" (\d+):(\d+)",s)}; row=[]
    for k in (1,2,3):
        t=subprocess.run(["python3","ownlp.py",str(k),str(n-1),"-"],capture_output=True,text=True).stdout; v=float(re.findall(r"\[([\d.]+),",t)[-1])
        true=min(y for x,y in ml.items() if x<=k)-2; assert v<=true+1e-6; row.append((k,round(v,3),true))
    print("nodes",n,"(bound, relaxation, true least leaves - 2):",row,flush=True)
