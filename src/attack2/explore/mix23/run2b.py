import sys, time
import design2
from frame_scan import kopt
# node-limited R1 backtracking
orig = design2.r1
def r1_lim(C, T3, k, lim=20000):
    C=sorted(C); T3=sorted(T3, reverse=True); usedv=set(); usedd=[False]*len(C); cnt=[0]
    def bt(i):
        if i==len(T3): return True
        cnt[0]+=1
        if cnt[0]>lim: return False
        c=T3[i]
        for j,d in enumerate(C):
            if usedd[j]: continue
            v=c-d
            if 1<=v<=k and v not in usedv:
                usedd[j]=True; usedv.add(v)
                if bt(i+1): return True
                usedd[j]=False; usedv.discard(v)
        return False
    return {} if bt(0) else None
design2.r1 = r1_lim
P=int(sys.argv[3])
for m in range(int(sys.argv[1]), int(sys.argv[2])+1):
    k=kopt(m); found=[]
    t=time.time()
    for E in range(1,k):
        O=k-E
        if 2*m*(E+2*O) <= (k-1)*(E+2*O)+E*O:
            r=design2.scan(m,E,O,P,1)
            if r: found.append((E,O,r[0][:3]))
    print(m,k,len(found),found[:2],round(time.time()-t,1),flush=True)
