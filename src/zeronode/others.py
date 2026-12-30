"""Are all the refusals the parity rule does not explain covered by the three shape rules? python3 others.py DIR sizes..."""
import sys
exec(open(__file__.rsplit('/',1)[0]+'/next.py').read().split('for n in')[0])
def rs(a,b):
    N=a+b+2
    return any(0<=b+1-(N//y-1)<=y-1 and (y%2==0 or (b+1-(N//y-1))%2==0) for y in range(1,N) if N%y==0)
star=lambda t: len(t)>0 and all(not c for c in t)
for n in map(int,sys.argv[2:]):
    got=collections.Counter()
    for l in open(f'{sys.argv[1]}/no{n}'):
        if l[0]!='E': continue
        X,Y=map(parse,l.split()[1:]); k='?'
        for A,B in ((X,Y),(Y,X)):
            if star(A) and len(B)==1 and star(B[0]) and not rs(len(A),len(B[0])): k='stars 2 apart'
            elif star(A) and sorted(map(str,B))==['[[]]','[[]]'] and not (len(A)%2 or len(A)%5==0): k='star + two legs'
            elif len(A)==1==len(B) and star(A[0]) and star(B[0]) and len(A[0])>1 and len(B[0])>1: k='stars 3 apart'
        got[k]+=1
    print(n,dict(got))
