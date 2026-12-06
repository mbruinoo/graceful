import sys
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/pk2')
import os
os.chdir('/home/user/graceful/src/attack2/explore/pk2')
sys.dont_write_bytecode=True
import pk2
os.chdir('/home/user/graceful/src/attack2/referee_stems_V')
sys.path.insert(0,'.')
import pkV
from treeV import build, verify
diff=[]
for k in range(5,6000):
    if pkV.inclass(k):
        if sorted(pk2.pairs(k))!=sorted(pkV.pairs(k)): diff.append(k)
print('pairs differ from pk2.py at',diff[:10],len(diff))
# k=21
k=21; m=10
P=[]
for hs,c in pkV.lower(k):
    for h in hs:P.append((h,c-h))
bl=[(range(1,6),1),(range(6,12),3),([k-8],-(k-8)),([12,14,16],4),([15,17],0),([19],-12),([21],-2)]
for I,d in bl:
    for i in I:P.append((3*k+1-i,3*k+1+i+d))
print('k=21 own blocks',pkV.check(21,P), 'pk2:',pkV.check(21,pk2.pairs(21)), sorted(P)==sorted(pk2.pairs(21)))
for M in (2,3,4,7): print(M,verify(*build(21,P,M)))
