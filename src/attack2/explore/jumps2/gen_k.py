# zero-free zero-sum X of size L: positives value set exactly [1,M]; negatives arbitrary values in [1,k] (any subset)
import sys
L0,L1,k=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
def parts_exact(M,size,total):
    out=[]
    def rec(v,left,s,acc):
        if v==0:
            if left==0 and s==0: out.append(acc[:])
            return
        for c in range(1,left+1):
            if c*v>s: break
            acc.extend([v]*c); rec(v-1,left-c,s-c*v,acc); del acc[len(acc)-c:]
    rec(M,size,total,[]); return out
def parts_any(k,size,total):
    out=[]
    def rec(v,left,s,acc):
        if v==0:
            if left==0 and s==0: out.append(acc[:])
            return
        for c in range(0,left+1):
            if c*v>s: break
            acc.extend([v]*c); rec(v-1,left-c,s-c*v,acc); del acc[len(acc)-c:]
    rec(k,size,total,[]); return out
for L in range(L0,L1+1):
    for M in range(1,L):
        for a in range(M,L):
            b=L-a
            for s in range(M*(M+1)//2+(a-M), M*(M+1)//2+(a-M)*M+1):
                if s>b*k or s<b: continue
                P=parts_exact(M,a,s)
                if not P: continue
                for n in parts_any(k,b,s):
                    for p in P: print(L,*p,*[-x for x in n])
