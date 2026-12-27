# the three-branch trees where two levels fail: one wrong leaf (never the chosen one) works?  exceptions at 15 to 18 nodes from two4
from near import solve
T=[((5,5,1),0,3),((7,3,1),0,3),((6,2,2),1,0),((6,3,2),0,3),((8,2,1),0,2),((7,3,2),0,3),((8,3,1),0,3),((10,1,1),0,3),((7,3,3),0,3),((9,3,1),0,3),((11,1,1),0,3),((8,5,1),0,3),((9,3,2),0,3),((11,2,1),0,2)]
for br,c,at in T:
    E=[(0,1),(0,2),(0,3)]; k=4; y=None
    for i,l in enumerate(br,1):
        for _ in range(l): E.append((i,k)); y=k if at==i else y; k+=1
    for _ in range(c): E.append((0,k)); y=k if at==0 else y; k+=1
    print(k,br,c,"leaf at",at,solve(k,E,y,30,1)[0],"two levels:",solve(k,E,y,30,0)[0],flush=True)
