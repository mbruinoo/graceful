# rescue.py : branches C with no slot at all: does the node above it (with extra leaves, or a leg) have a slot?  exact, from out/all.txt (16 nodes)
from collections import defaultdict
from nogap import adj,canon,parse
S={}
for l in open('out/all.txt'):
    k,f,s,*_=l.split();S[k]=int(s)
def kids(k):
    o=[];d=0;st=1
    for i in range(1,len(k)-1):
        d+=1 if k[i]=='(' else -1
        if d==0:o.append(k[st:i+1]);st=i+1
    return o
def norm(k): return k if k in S else fix[tuple(sorted(kids(k)))]
# names in the file order children by index; look a set of children up through a table
fix={tuple(sorted(kids(k))):k for k in S}
def look(ch): return S.get(fix.get(tuple(sorted(ch))))
R=[('q alone',[]),('q + leaf',['()']),('q + 2 leaves',['()']*2),('q + 3 leaves',['()']*3),('q + leg of 2',['(())']),('q + leg of 3',['((()))']),('q + leaf + leg 2',['()','(())'])]
print('nodes of C, no slot |',' | '.join(r[0] for r in R),'| q alone and both q+leaf fail')
for n in range(7,15):
    C=[k for k in S if k.count('(')==n and S[k]==0];row=[]
    for nm,x in R:
        v=[look([k]+x) for k in C];row.append('-' if v and v[0] is None else '%d'%sum(z==0 for z in v))
    print(n,len(C),'|',' | '.join(row))
    if n in(11,12): print('   still none with q + leaf:',[k for k in C if look([k,'()'])==0][:14])
