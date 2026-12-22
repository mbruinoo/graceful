import subprocess,os
from concurrent.futures import ThreadPoolExecutor
B=os.environ.get('EXACT','./exact')
def fmt(mode,w):return f"{mode} {len(w)} "+' '.join(f"{K} {len(a)} "+' '.join(map(str,a)) for K,a in w)
def run(qs,lim=20000000,par=4):
    ch=[qs[i::par] for i in range(par)]
    def f(c):
        o=subprocess.run([B,str(lim)],input='\n'.join(fmt(*q) for q in c),capture_output=True,text=True).stdout.split();assert len(o)==len(c);return o
    out=[None]*len(qs)
    with ThreadPoolExecutor(par) as P:
        for i,o in enumerate(P.map(f,ch)):out[i::par]=o
    return out
