from check import *
ed=((0,1),(0,3),(0,4),(2,4)); m=4
for p in range(0,6):
    print("p",p,"d",dist(2,p,None),[ (k,works(ed,m,2,p,k)) for k in range(1,9)])
