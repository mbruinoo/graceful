import subprocess, sys, math
from functools import lru_cache
def B(m,S):
    s=S-m
    e=min(S%m, max(0,S-2*m))
    t=(S-m-e)//m+1
    X=2**(t-1)*(S+m+1+e)-S
    Nst=3*X+ -(-(7*(S-m)+4)//2)
    return max(Nst,2*S-m+2)-S, (t,e,X,Nst)
def Bmax_over_e(m,S):   # brute max over all e in [0,max(0,s-m)]
    s=S-m; best=0
    for e in range(0,max(0,s-m)+1):
        if S-m-e<0: continue
        t=(S-m-e)//m+1
        X=2**(t-1)*(S+m+1+e)-S
        best=max(best,3*X-(-(7*(S-m)+4)//2)*-1)
    return best
def parts(S, maxp=None):
    if maxp is None: maxp=S
    if S==0: yield []; return
    for p in range(min(S,maxp),0,-1):
        for rest in parts(S-p,p): yield [p]+rest
def hasblock(m,legs):
    r=subprocess.run(['./tb',str(m),'0']+[str(x) for x in legs],capture_output=True,text=True,timeout=300).stdout
    return int(r.split('blocks=')[1].split()[0])>0
if __name__=='__main__':
    Smax=int(sys.argv[1]); out=[]
    for m in range(1,7):
        for S in range(m,Smax+1):
            Bv,(t,e,X,Nst)=B(m,S)
            # check e* is really argmax of N(e)
            s=S-m; vals=[]
            for ee in range(0,max(0,s-m)+1):
                tt=(S-m-ee)//m+1; XX=2**(tt-1)*(S+m+1+ee)-S; vals.append(3*XX)
            assert max(vals)==3*X, (m,S)
            if Bv+S>128: 
                print(f"m={m} S={S} B={Bv} (N_B={Bv+S}) beyond search range"); continue
            for sh in parts(S):
                if sh and False: pass
                last=0; viol=[]
                for b in range(1,129-S):
                    hb=hasblock(m,sh+[b])
                    if hb: last=b
                    if hb and b>=Bv: viol.append(b)
                print(f"m={m} S={S} B={Bv} shorts={sh}: largest b with block (b<=%d)={last}; blocks at b>=B: {viol}"%(128-S),flush=True)
