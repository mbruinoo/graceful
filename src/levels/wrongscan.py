# least number of wrong nodes over all three-branch trees on n nodes: wrongscan.py n [seconds]
import sys,subprocess,re
from concurrent.futures import ThreadPoolExecutor
n=int(sys.argv[1]); sec=float(sys.argv[2]) if len(sys.argv)>2 else 20; J=[]
for c in range(0,3):
    r=n-4-c
    for a in range(1,r):
        for b in range(1,a+1):
            d=r-a-b
            if 1<=d<=b: J.append((c,a,b,d))
def go(j):
    try: return subprocess.run(["./wrong",*map(str,j)],capture_output=True,text=True,timeout=sec).stdout
    except subprocess.TimeoutExpired: return None
mx={};to=0
for j,o in zip(J,ThreadPoolExecutor(3).map(go,J)):
    if o is None: to+=1; continue
    for w,a,b,l in re.findall(r"on ([\w ]+?): (\d+)/(\d+)/(\d+)",o):
        if int(a)>0: mx.setdefault(int(l),[]).append((j[1:],f"+{j[0]}",w,f"{a}/{b}/{l}"))
print(f"n={n} trees {len(J)} timeouts {to}:",{k:len(v) for k,v in sorted(mx.items())},"worst:",mx[max(mx)][:4] if mx else None,flush=True)
