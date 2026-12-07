import sys; sys.dont_write_bytecode=True
from check import is_block
def fam(m,t):
    L=[]
    for i in range(1,m+1):
        b=m+t+i; L.append((b+5*m+3+4*t-2*i, b, b+3*m+2+2*t-2*i))
    for i in range(1,m+t):
        b=2*m+2+2*t+i; L.append((b+5*m+4*t-2*i, b, b+3*m-1+2*t-2*i))
    for j in range(1,t+1): L.append((5*m+4*t+1+j, 2*m+2*t+2-j, m+j))
    L+=[(7*m+6*t+2,2*m+2*t+2,5*m+4*t+1),(7*m+6*t+3,2*m+t+1,5*m+5*t+2)]
    return L
for t in range(1,8):
    print(t,[m for m in range(0,40) if is_block(m,2*m+1+2*t,fam(m,t))])
