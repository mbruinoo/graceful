"""sweep.py k from to step scratch : a whole-number NO for the path on every n = from, from+step, ... <= to.
Certificates are made by ownlp.py (stopping early), then re-tested by heavy() of extra.py (separate code). One line per size."""
import sys,subprocess,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"extra.py")).read(); ns={}
exec(src[:src.index("z=json.load")],ns); heavy=ns["heavy"]
k,lo,hi,st=map(int,sys.argv[1:5]); d=sys.argv[5]; env=dict(os.environ,STOP="0.002",OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
for n in range(lo,hi+1,st):
    f=f"{d}/s{k}_{n}.txt"; subprocess.run([sys.executable,"ownlp.py",str(k),str(n-1),f],env=env,stdout=subprocess.DEVNULL)
    ok=False; t=None
    if os.path.exists(f):
        L=[list(map(int,x.split())) for x in open(f).read().strip().split("\n")]; (K,N,S),a,b=L
        t=2*b[0]+sum(b[1:])+sum(a); ok=K==k and N==n-1 and len(a)==N and len(b)==N+1 and max(b)<=0 and min(b)>=-S and heavy(k,N,a,b)<=0 and t>0
    print(k,n,"NO" if ok else "FAILED",t,flush=True)
