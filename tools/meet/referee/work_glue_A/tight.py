# tight.py onebranch NB | two NB | hubs DMAX : v gets only as many spares as it needs to have the largest degree
import sys,itertools
from cover import rooted
from roots_lib import bran   # roots_lib: the function bran of roots.py
from fam import tree,star,stem
f,N=sys.argv[1],int(sys.argv[2])
if f=='onebranch':
    for b in rooted(N):
        D=bran(b);print('('+'()'*(D-1)+b+')')
if f=='two':
    for i in range(3,N//2+1):
        for b in rooted(i):
            for c in rooted(N-i):
                D=max(bran(b),bran(c))
                if D>=3:print('('+'()'*(D-2)+b+c+')')
if f=='hubs':
    for D in range(3,N+1):
        for q in range(1,4):
            for c in itertools.combinations_with_replacement(range(0,D),q):
                if q>D-1:continue
                x=tree(*[star(i) for i in c])
                for k in range(0,5):
                    t=tree(*[star(0)]*(D-1),stem(k,x));
                    if 17<t.count('(')<=34:print(t)
