import itertools,sys
for M in range(2,9):
    got=set()
    for p in itertools.permutations(range(M)):
        N=[M+y-2*p[y] for y in range(M)]
        if min(N)>=1: got.add(tuple(sorted(N)))
    # H-type N of size M, sum M(M+1)/2, gaps<=2
    tgt=set()
    def rec(v,left,s,acc):
        if left==0:
            if s==0: tgt.add(tuple(sorted(acc)))
            return
        if v==0: return
        for c in range(left,-1,-1):
            if c*v<=s: rec(v-1,left-c,s-c*v,acc+[v]*c)
    rec(2*M,M,M*(M+1)//2,[])
    def gap(N):
        S=sorted(set(N)); return max(b-a for a,b in zip([0]+S,S))
    H=[t for t in tgt if gap(t)<=2]
    miss=[t for t in H if t not in got]
    print(M,len(got),len(H),len(miss),miss[:4])
