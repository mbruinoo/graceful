"""three equal legs (and two almost equal), the smallest shape; w=27 and w=81. For w=81 lengths with few rows 3.3 are taken, to keep the tree small."""
import build8;from t1 import *
for i in range(6): go(SP(90000+i,90000+i,90000+i),3,i,300)
build8.EDGE=1200;Ln=build8.build.L.setdefault(4,Lines(4))
S=SP(900000,900000,900000);c,_=colours(S);a=upper(Ln,{0,1,2},S,c,0,0,random.Random(1))[0].F+upper(Ln,{3},S,c,0,0,random.Random(1))[0].F
n=0
for l in range(900000,900200):
    s=next(s for s in range(81) if (3*l-a-2*s)%81==0)
    if s<=2 and n<2: n+=1;go(SP(l,l,l),4,l,300)
