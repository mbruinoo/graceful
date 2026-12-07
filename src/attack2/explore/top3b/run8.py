import sys; sys.dont_write_bytecode=True
from ext_from import run
m=6
base=dict(pieces=[dict(l=m+2,B=m+2,E=3*m+8,F=4*m+14,sb=1,sp=-2,sq=1,u2=1,u3=1),
                  dict(l=m,B=2*m+6,E=3*m+9,F=3*m+13,sb=1,sp=-2,sq=1,u2=1,u3=1),
                  dict(l=2,B=4*m+10,E=m+3,F=3*m+14,sb=1,sp=2,sq=-2,u2=1,u3=1)],
          gadgets=[(7*m+21,4*m+13,5*m+15),(4*m+14,m+1,4*m+10),(5*m+17,2*m+6,3*m+7),(7*m+24,2*m+5,m+2)])
run(base, m, 7, 2, 2, 250)
