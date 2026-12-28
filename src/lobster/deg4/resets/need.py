"""python3 need.py R.bin L [MINPAIRS]: the missing (p,q), p,q<=5, of stretches of length L with at least MINPAIRS pairs already.
Lines 'word q p' for blocks.cpp DEMAND (one block of that word from place p to place q). Each word once up to reversal."""
import sys, array
LT="0123456789abcde"
def table(f,L):
    a=array.array('I'); a.frombytes(open(f,'rb').read()); off=sum(15**d*6 for d in range(1,L)); return a[off:off+15**L*6]
def word(k,L): return "".join(LT[k//15**(L-1-i)%15] for i in range(L))
def code(w):
    k=0
    for c in w: k=k*15+LT.index(c)
    return k
if __name__=="__main__":
    L=int(sys.argv[2]); R=table(sys.argv[1],L); mn=int(sys.argv[3]) if len(sys.argv)>3 else 0
    for k in range(15**L):
        w=word(k,L); r=w[::-1]
        if w>r: continue
        have=sum(bin(R[k*6+p]&63).count("1") for p in range(6))
        if have<mn: continue
        for p in range(6):
            for q in range(p if w==r else 0,6):
                if not R[k*6+p]>>q&1: print(w,q,p)
