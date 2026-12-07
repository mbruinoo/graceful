import itertools
for L in range(1,10):
    sols=[]
    for a in itertools.permutations(range(1,L+1)):
        p=(0,)+a
        d=[abs(p[i]-p[i+1]) for i in range(L)]
        if len(set(d))==L: sols.append(a)
    zz=[];lo,hi=1,L
    for i in range(L):
        if i%2==0: zz.append(hi);hi-=1
        else: zz.append(lo);lo+=1
    print(L,len(sols),sols==[tuple(zz)])
