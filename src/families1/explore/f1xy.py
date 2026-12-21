import sys
from blocks2 import ok_line, configs2
from lastp import C1
def F1(L,u):
    h=(L-1)//3; d=(h+1)//2; s=h+2; core=C1(L-1)
    return core[:s]+['x']*u+['p%d'%L]+['x']*(u+d)+core[s:]
for L in [int(z) for z in sys.argv[1].split(',')]:
    h=(L-1)//3; d=(h+1)//2
    for u in range(0,3):
        b=F1(L,u); assert ok_line(b,L)
        s=configs2(b,L,T=4,kinds=('sep','xx','xy','yx'))
        print(L,'d',d,'u',u,s[:6])
