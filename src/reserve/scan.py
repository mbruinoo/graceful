#!/usr/bin/env python3
"""python3 scan.py  ->  tables/scan.csv : the least reserve on a ladder of sizes, per family, kind, rule and n.
A cell succeeds when at least half of the trees holding a reserve of that size are finished (60 s per cell,
so large cells are cut short by time: an upper bound on the least reserve, never a lower one)."""
import subprocess, os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LADDER=[3,4,6,8,10,14,18,23,30,38,48,60,75,95,120,150,190,240,300,375,470,600]
NS=[30,60,120,250,500,1000]
FAM={'leaf':['random','spider3','spidersq','comb','dprime'],'path2':['random','spider2','spidersq'],
     'pend':['tower','path','spidersq'],'inner':['tower','path','spidersq']}
try: old={tuple(l.split(',')[:5]):l.strip().split(',')[5:] for l in open('tables/scan.csv') if not l.startswith('kind')}
except FileNotFoundError: old={}
out=open('tables/scan.csv','a')
if not old: out.write('kind,family,rule,n,r,trees_holding,solved\n')
def job(a):
    kind,fam,rule=a; start=0
    for n in NS:
        if (rule=='uni' and n>60) or (rule=='lf' and n>250): break
        verdict=None
        for i in range(start,len(LADDER)):
            r=LADDER[i]
            if r>0.8*n or (kind in ('pend','inner') and r>120): break
            key=(kind,fam,rule,str(n),str(r))
            if key in old: d={'have':int(old[key][0]),'solved':int(old[key][1])}
            else:
                trees,secs=('8','40') if n<1000 else ('4','30')
                p=subprocess.run(['./reserve',kind,fam,str(n),str(r),rule,trees,'3000' if kind in ('leaf','path2') else '100000','1',secs],capture_output=True,text=True,timeout=900)
                w=p.stdout.split(); d={w[j]:int(w[j+1]) for j in range(5,len(w),2)}
                out.write(f"{kind},{fam},{rule},{n},{r},{d['have']},{d['solved']}\n"); out.flush()
            if d['have']<(4 if n<1000 else 3): verdict='no room' if r>8 else None
            elif 2*d['solved']>=d['have']: verdict=r; start=max(0,i-2); break
            if verdict=='no room': break
        print(kind,fam,rule,n,verdict,flush=True)
jobs=[(k,f,rule) for rule in ['lfm','lf','uni'] for k,fs in FAM.items() for f in fs]
with ThreadPoolExecutor(4) as ex: list(ex.map(job,jobs))
