# row a of the writer's Theorem 2: how many type-0 lines of lemmaW.txt have at most 3 nodes of B on v's colour?
# python3 bq.py   (reads the writer's list; colours as in checkW.py: spine alternates, then each letter hangs off it)
import os
tot=few=0
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../notes/proofs/check_lobster_every/lemmaW.txt')):
    f=line.split(); w,x,ty=f[0],int(f[1]),int(f[2]); side=[]
    for i,c in enumerate(w):
        side.append(i%2)
        if c!='0': side+=[1-i%2]+[i%2]*(int(c)-1)
    if ty==0: tot+=1; few+=side.count(side[x])<=3
print(few,'of',tot)
