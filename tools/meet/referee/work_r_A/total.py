# total.py CASES < all lines : every attack case has a line, each checked again from the definition ; smallest / largest tree
import sys
from lib import *
Y={}
for l in sys.stdin:
    t=l.split()
    if len(t)>2: Y.setdefault(enc(parse(t[0])),(t[0],t[2]))
c=ok=0;no=[];sz=[]
for l in open(sys.argv[1]):
    s=enc(parse(l.strip())); c+=1
    if s in Y: assert check(Y[s][0],list(map(int,Y[s][1].split(',')))); ok+=1; sz.append(len(s)//2)
    else: no.append(s)
print('cases',c,'with a checked line',ok,'nodes',min(sz),'to',max(sz),'without:',no)
