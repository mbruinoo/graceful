import sys, random, subprocess, time, networkx as nx
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode=True
from jobs import *
t0=time.time()
for n in (13,14):
    rng=random.Random(n); done=tried=0; res={}; half=time.time()
    while time.time()-half<240:
        T=nx.from_prufer_sequence([rng.randrange(n) for _ in range(n-2)])
        seen={}
        for y in leaves(T): seen.setdefault(code(T,y),y)
        ks=[]; tried+=1
        for y in seen.values():
            try: o=subprocess.run([os.environ.get('PARTNERS','./partners'),'nodes'],input=line(100*tried+y,T,[y]),capture_output=True,text=True,timeout=15).stdout.split()
            except subprocess.TimeoutExpired: break
            if len(o)<8: break
            ks.append(int(o[3]) if int(o[3])>=0 else 99)
        if len(ks)==len(seen): done+=1; res[min(ks)]=res.get(min(ks),0)+1
    print(f"n={n} random trees finished={done} tried={tried} spread of k(T)={dict(sorted(res.items()))}",flush=True)
