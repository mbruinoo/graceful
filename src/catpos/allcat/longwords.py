"""longwords.py N COUNT SEED [MODE]: random words with N nodes (both end letters 0) with long bare runs. MODE mix, one (one run of at least half the tree), tail, few (1 to 5 leafed steps)"""
import sys,random
N,C,seed=map(int,sys.argv[1:4]); mode=sys.argv[4] if len(sys.argv)>4 else 'mix'; r=random.Random(seed)
def nodes(w): return len(w)+w.count('1')
def fill(k,big):
    w=''
    while nodes(w)<k:
        x=r.random(); w+='0'*r.randint(1,big if x<.5 else 3); w+='1'*r.randint(1,6 if r.random()<.3 else 2)
    while nodes(w)>k: w=w[:-1]
    return w+'0'*(k-nodes(w))
for _ in range(C):
    k=N-2
    if mode=='mix': w=fill(k,max(4,N//4))
    elif mode=='few':
        o=r.randint(1,5); L=k-o; s=set(r.sample(range(L),o)); w=''.join('1' if i in s else '0' for i in range(L))
    else:
        b=r.randint(k//2,k-6); a=0 if mode=='tail' else r.randint(0,k-b); w=fill(a,4)+'0'*b+fill(k-b-a,4)
        if mode=='tail' and r.random()<.5: w=w[::-1]
    print('0'+w+'0')
