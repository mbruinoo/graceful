import sys; sys.dont_write_bytecode=True
from fixed import solve, show
R=lambda a,b: list(range(a,b+1))
for m in range(3,14):
    k=2*m+3
    X=R(m+1,3*m)+R(3*m+4,3*m+6); Y=R(3*m+1,3*m+3)+R(3*m+7,5*m+5)+[6*m+3]
    Z=R(5*m+6,5*m+8)+R(6*m+4,7*m+9); P3=R(m+1,3*m+3); P2=R(3*m+4,5*m+5)+[6*m+3]
    st,legs=solve(X,Y,Z,P3,P2,tl=30,minbreaks=False,workers=4)
    print(m,st,flush=True)
