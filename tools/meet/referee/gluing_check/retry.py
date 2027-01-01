# settle the pairs the first pass left undecided, with the second node order and a larger limit
import sys,subprocess,re
from lib import *
exe,log,budget,lim=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4])
import time; t0=time.time()
def mk(arg):
    z=Z.__new__(Z); z.memo={}; z.p=subprocess.Popen([exe]+arg,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1); return z
a1,a2=mk([]),mk(["inner"]); left=0; done=0; todo=[l.split() for l in open(log) if l.startswith("undecided")]
for _,a,b,za,zb,c in todo:
    za,zb=int(za),int(zb); pr=max(1,za)*max(1,zb); g=glue(a,b)
    if time.time()-t0>budget: print("undecided",a,b,za,zb,c); left+=1; continue
    c2,s=a2(g,cap=pr,lim=lim); how="inner"
    if c2<pr and s==2: c2,s=a1(g,cap=pr,lim=lim); how="wide"
    if c2>=pr: done+=1
    elif s==0 and c2==0 and is_exc(g): done+=1
    elif s==2: left+=1; print("undecided",a,b,za,zb,c2)
    else: print("FAILURE",a,b,za,zb,c2)
print("retried",len(todo),"settled",done,"left",left)
