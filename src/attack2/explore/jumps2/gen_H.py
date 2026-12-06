# Class H: zero-free, zero-sum; positive value set exactly [1,M];
# negative value set V with 0 = v0 < v1 < ... gaps <= 2.  Prints "L x1 ... xL".
import sys
L0,L1=int(sys.argv[1]),int(sys.argv[2])
def pos_parts(M,size,total):
    out=[]
    def rec(v,left,s,acc):
        if v==0:
            if left==0 and s==0: out.append(acc[:])
            return
        if s< v*(v+1)//2 or left<v: return
        for c in range(1,left-(v-1)+1):
            if c*v>s: break
            acc.extend([v]*c); rec(v-1,left-c,s-c*v,acc); del acc[len(acc)-c:]
    rec(M,size,total,[]); return out
def neg_parts(size,total,maxv):
    out=[]
    # build values descending from top value t; consecutive present values differ by <=2, smallest <=2
    def rec(v,left,s,acc,last):  # last = smallest present value so far (or None)
        if left==0:
            if s==0 and last is not None and last<=2: out.append(acc[:])
            return
        if v==0: return
        if last is not None and last-v>2: return
        if s<left: return
        for c in range(min(left,s//v),-1,-1):
            if c==0 and last is None: continue  # top value must be present
            acc.extend([v]*c); rec(v-1,left-c,s-c*v,acc,v if c else last); del acc[len(acc)-c:]
    for t in range(1,maxv+1): rec(t,size,total,[],None)
    return out
for L in range(L0,L1+1):
    for M in range(1,L):
        for a in range(M,L):
            b=L-a
            for s in range(M*(M+1)//2+(a-M), M*(M+1)//2+(a-M)*M+1):
                if s<b or s>b*(L-1): continue
                P=pos_parts(M,a,s)
                if not P: continue
                N=neg_parts(b,s,L-1)
                for p in P:
                    for n in N: print(L,*p,*[-x for x in n])
