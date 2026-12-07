"""R3-reversed in the same three-rotation shape (k=6m+3, no difference legs), for the picture."""
import sys; sys.dont_write_bytecode=True
from check import check
def R_legs(m):
    L=[]
    for x in range(m+1,2*m+1):   L.append((2*x+7*m+4, x))   # b1 -> top of Y
    for x in range(2*m+1,3*m+2): L.append((2*x+5*m+3, x))   # b1 -> bottom of Y
    for x in range(3*m+2,4*m+2): L.append((2*x-m, x))       # b2 -> top of b1
    for x in range(4*m+2,5*m+3): L.append((2*x-3*m-1, x))   # b2 -> bottom of b1
    for y in range(7*m+4,8*m+4): L.append((2*y-3*m-1, y))   # Y -> top of b2
    for y in range(8*m+4,9*m+5): L.append((2*y-5*m-2, y))   # Y -> bottom of b2
    return L
print('R3-reversed fails:',[m for m in range(1,301) if not check(m,6*m+3,R_legs(m))[0]])
