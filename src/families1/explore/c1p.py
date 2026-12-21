import sys
from blocks2 import configs2, ok_line
from blocks import zz
def C1p(L,a):
    P=['p%d'%i for i in range(1,L+1)]
    z=zz(['w']+P)[::-1]      # w on top, p1 on slot 0 of z
    core=['A','B']+z
    s=(L+5)//3
    line=core[:s]+['x']*a+core[s:]
    return line
for L in [int(z) for z in sys.argv[1].split(',')]:
    for a in range(0,7):
        ln=C1p(L,a); assert ok_line(ln,L),(L,a,ln)
        s=configs2(ln,L,T=4,kinds=('yy','sep','xy','yx'),endB=False)
        print(L,L%15,a,len(s),s[:4])
