# scan rho over few-inner-node trees: famscan.py n s count seed LV
import sys,random,subprocess
from concurrent.futures import ThreadPoolExecutor
n,s,cnt,seed,LV=map(int,sys.argv[1:6]); random.seed(seed); jobs=[]
while len(jobs)<cnt:
    par=[random.randrange(i) for i in range(1,s)]
    deg=[0]*s
    for i,p in enumerate(par,1): deg[i]+=1; deg[p]+=1
    l=[1 if d==1 else 0 for d in deg]; r=n-s-sum(l)
    if r<0: continue
    w=[random.choice([0,0,1,4]) for _ in range(s)]
    if not sum(w): continue
    for _ in range(r): l[random.choices(range(s),w)[0]]+=1
    jobs.append((" ".join(map(str,par))," ".join(map(str,l))))
def go(j):
    try: o=subprocess.run(["./radius",str(LV),*j],capture_output=True,text=True,timeout=20).stdout.strip()
    except subprocess.TimeoutExpired: o="timeout"
    return j,o
from collections import Counter
C=Counter(); W=[]
for j,o in ThreadPoolExecutor(3).map(go,jobs):
    r=o.split("rho=")[1].split()[0] if "rho=" in o else "t"; C[r]+=1; W.append((r,j,o))
print(n,s,dict(C)); 
for r,j,o in sorted(set((r,j,o) for r,j,o in W if r!="t"),key=lambda z:-int(z[0]))[:4]: print("   ",j,o)
