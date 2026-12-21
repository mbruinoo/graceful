# C1 core for path p1..p_{L-1} (L-1 = 0 mod 3) + x-block of size a at s=(L+5)/3 ; then try to insert p_L anywhere
import sys
from blocks2 import ok_line
from blocks import zz
def C1(Lp):
    P=['p%d'%i for i in range(1,Lp+1)]
    return ['B','A']+zz(['w']+P)[::-1]
if __name__=="__main__":
 for L in [int(z) for z in sys.argv[1].split(',')]:
     row=[]
     for a in range(0,13):
         core=C1(L-1); s=(L+5)//3
         ln=core[:s]+['x']*a+core[s:]; assert ok_line(ln,L-1)
         gs=[g for g in range(len(ln)+1) if ok_line(ln[:g]+['p%d'%L]+ln[g:],L)]
         row.append((a,gs))
     print(L, L%15, row)
