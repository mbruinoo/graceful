# all zero-free zero-sum multisets of size L with |values| <= L-1
import sys
L0,L1=int(sys.argv[1]),int(sys.argv[2])
def parts(n_items,total,maxv):
    # multisets of n_items values in [1,maxv] summing to total
    out=[]
    def rec(v,left,s,acc):
        if left==0:
            if s==0: out.append(acc[:])
            return
        if v==0 or s<left or s>left*v: return
        for c in range(min(left,s//v),-1,-1):
            acc.extend([v]*c); rec(v-1,left-c,s-c*v,acc); del acc[len(acc)-c:]
    rec(maxv,n_items,total,[]); return out
for L in range(L0,L1+1):
    for a in range(1,L):
        b=L-a
        for s in range(max(a,b),min(a,b)*(L-1)+1):
            P=parts(a,s,L-1)
            if not P: continue
            N=parts(b,s,L-1)
            for p in P:
                for n in N: print(L,*p,*[-x for x in n])
