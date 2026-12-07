import sys
from w3top import search
m=int(sys.argv[1]); k=int(sys.argv[2]); slack=int(sys.argv[3]); ar=int(sys.argv[4])
t=(k-3)//2
r=search(m,t,want=2,slack=slack,ars=[ar])
for c in r:
    print(m,k,(c['ar'],c['br'],c['n'],c['w'],c['s'],c['h'],c['c0']),'lo',c['lo'],'G',c['G'])
    print('   ',sorted((p,x,p-x) for p,x in c['wing'].items()),flush=True)
print('done',m,k,len(r))
