#!/usr/bin/env python3
# least reserve r at which the share of cores that finish is >= 1/10 and >= 1/2 (search over a geometric ladder of r)
import subprocess,sys,time
from multiprocessing import Pool
def ladder(lim,r=2):
    while r<=lim:
        yield r
        r=max(r+1,round(r*1.15))
def share(kind,fam,n,k,r,rule,trials,seed):
    try: o=subprocess.run(['./modk',kind,fam,str(n),str(k),str(r),rule,str(trials),str(seed)],capture_output=True,text=True,timeout=150).stdout.split()
    except subprocess.TimeoutExpired: return None
    held=int(o[o.index('held')+1]); return (int(o[o.index('solved')+1])/held if held else -1), o
def cell(job):
    kind,fam,n,k,rule,trials=job; L=list(ladder(int(n*0.6),{'leaf':2,'path2':4,'bare3':6}[kind])); memo={}
    def f(i):
        if i not in memo: memo[i]=share(kind,fam,n,k,L[i],rule,trials,1)
        return memo[i]
    out=[]
    for th in (0.1,0.5):
        lo,hi,step=-1,None,4
        i=0 if not out or out[-1] is None else L.index(out[-1])
        lo=i-1
        # climb, then bisect
        while i<len(L):
            v=f(i)
            if v is None or v[0]<0: break
            if v[0]>=th: hi=i; break
            lo=i; i+=step
        if hi is None and i>=len(L):
            v=f(len(L)-1)
            if v and v[0]>=th: hi=len(L)-1
        while hi is not None and hi-lo>1:
            md=(lo+hi)//2; v=f(md)
            if v and v[0]>=th: hi=md
            else: lo=md
        out.append(None if hi is None else L[hi])
    line=f"{kind} {fam} {n} {k} {rule} {trials} r10 {out[0]} r50 {out[1]}"
    print(line,flush=True); return line
if __name__=='__main__':
    jobs=[tuple([a,b,int(c),int(d),e,int(f)]) for a,b,c,d,e,f in (l.split() for l in sys.stdin)]
    jobs.sort(key=lambda j:j[2])
    with Pool(int(sys.argv[1])) as p: list(p.imap_unordered(cell,jobs))
