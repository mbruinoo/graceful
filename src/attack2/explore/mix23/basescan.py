import sys
sys.dont_write_bytecode = True
from emcheck import cfloor
def coin(m,E,O): return 2*m*(E+2*O) <= (E+O-1)*(E+2*O)+E*O
def liftp(m,E,O):
    R=E+2*O; v0=E-m; m2=2*R+m-1; O2=O+R+m; return m2, m2+v0, O2
hits={}
for m in range(0,13):
    for v0 in range(0,4):
        E=m+v0
        for O in range(1,3*m+8):
            if not coin(m,E,O) or E+O-1 < 1: continue
            p=(m,E,O); L=[]
            for lev in range(1,5):
                p=liftp(*p)
                if p[0] > 5000: break
                if p[1]+p[2]==cfloor(p[0]): L.append(p[0])
            if L: hits[(m,E,O)]=L
for b in sorted(hits): print(b, hits[b])
