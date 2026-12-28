"""python3 -I b1.py starts.txt rows : (B1) each start s (from its place) followed by m bare nodes, m = 11..22, has one block to place 5,
and 12 bare nodes have a block from 5 to 5; so by the ring join every m >= 11 is covered.  Rows are read forwards and backwards."""
import sys
have=set()
for l in open(sys.argv[2]):
    k,p,w,q,g,*_=l.split()
    if k=="B" and g=="1": have.add((int(p),w,int(q))); have.add((int(q),w[::-1],int(p)))
miss=[]
if (5,"e"*12,5) not in have: miss.append("e^12 5 5")
n=0
for l in open(sys.argv[1]):
    s,p=l.split()
    for m in range(11,23):
        n+=1
        if (int(p),s+"e"*m,5) not in have: miss.append((s,p,m))
print("starts x lengths",n,"missing",len(miss),miss[:5])
