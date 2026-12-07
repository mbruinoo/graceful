import sys; sys.dont_write_bytecode=True
from ext_from import run
m=int(sys.argv[1])
base=dict(pieces=[dict(l=m,B=m+2,E=3*m+6,F=4*m+12,sb=1,sp=-2,sq=1,u2=1,u3=1),
                  dict(l=m+1,B=2*m+4,E=3*m+9,F=3*m+9,sb=1,sp=-2,sq=1,u2=1,u3=1)],
          gadgets=[(4*m+11,3*m+6,2*m+3),(7*m+16,4*m+10,5*m+14),(5*m+13,m+1,4*m+9),(7*m+17,4*m+8,3*m+7),(7*m+18,2*m+4,m+2)])
run(base, m, 5, 2, 2, 150)
