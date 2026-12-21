import sys
# spid.py LO HI [K=3]: all spiders with K legs on LO..HI dots
lo,hi=int(sys.argv[1]),int(sys.argv[2]); K=int(sys.argv[3]) if len(sys.argv)>3 else 3
def parts(s,k,m):
    if k==1:
        if s>=m: yield (s,)
        return
    for a in range(m,s//k+1):
        for r in parts(s-a,k-1,a): yield (a,)+r
for n in range(lo,hi+1):
    for L in parts(n-1,K,1):
        E=[];x=1
        for a in L:
            p=0
            for _ in range(a): E.append('%d-%d'%(p,x)); p=x; x+=1
        print(' '.join(E))
