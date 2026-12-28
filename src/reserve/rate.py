#!/usr/bin/env python3
"""python3 rate.py  ->  tables/rate.csv : the share of single loose cores (parity and pairing good) that finish."""
import subprocess, os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
out=open('tables/rate.csv','w'); out.write('kind,family,rule,n,r,cores,finished,parity_dead,built,pairing_dead,no_option,gave_up\n')
def cell(kind,fam,rule,n,r,trees):
    p=subprocess.run(['./reserve',kind,fam,str(n),str(r),rule,str(trees),'1','2',str(trees*6)],capture_output=True,text=True,timeout=1500)
    w=p.stdout.split(); d={w[j]:int(w[j+1]) for j in range(5,len(w),2)}
    out.write(f"{kind},{fam},{rule},{n},{r},{d['have']},{d['solved']},{d['parity']},{d['built']},{d['transport']},{d['impossible']},{d['unfinished']}\n"); out.flush()
    return d
def job(a):
    kind,fam,rule,n=a; trees=120 if n<=250 else 40
    r=max(4,int(n**0.5*0.7))
    while r<0.5*n:
        d=cell(kind,fam,rule,n,r,trees)
        if d['have']<trees//3: break
        if d['solved']>=0.3*d['have']: break
        r=max(r+2,int(r*1.2))
    print(a,r,flush=True)
jobs=[('leaf',f,'lfm',n) for n in [60,120,250,500] for f in ['random','spider3','comb']]
jobs+=[('leaf','random',rule,n) for n in [60,120,250] for rule in ['lf','uni']]
jobs+=[('path2','random','lfm',n) for n in [60,120,250]]
jobs.sort(key=lambda a:a[3])
with ThreadPoolExecutor(4) as ex: list(ex.map(job,jobs))
