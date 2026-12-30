import sys,random,time
from multiprocessing import Pool
from refA import *
TREES=dict(path=(path,8),caterpillar=(caterpillar,6),cat3=(cat3,6),binary=(binary,6),rand=(randdeg,5),
  subbin_even=(subbin_even,8),subbin_odd=(subbin_odd,8),spider=(spiderpaths,8),comb=(comb,8),evenlegs=(evenlegs,8))
def job(a):
    name,k,control,N=a
    fn,s=TREES[name];T=fn(N,random.Random(k))
    res=attempt(T,k,s,7,control)
    if not res[0] and not control:
        T=fn(3*N,random.Random(k)); res=attempt(T,k,s,8)
        return a,res[0],res[1],"retried at 3x"
    return a,res[0],res[1],""
if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="main": jobs=[(t,k,None,max(40000,4000*k)) for t in TREES for k in (2,3,4,6,8,9,12,16,24,25)]
    elif mode=="ctl": jobs=[(t,k,c,40000) for t in ("path","binary","cat3","evenlegs") for k in (3,8) for c in ("alike","noF","noswap","textlambda")]
    with Pool(4) as p:
        for a,ok,info,note in p.imap(job,jobs):
            print(a[0],a[1],a[2] or "",ok,info,note,flush=True)
