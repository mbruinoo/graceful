# Lemma "rich and 75 nodes means 20 letters", and the other counts, by dynamic programming over all rich words.
from common import rich,shape,nn
import itertools
def ok7(s):return rich(s)
best={'':0};res={}
for L in range(1,21):
    nxt={}
    for tail,m in best.items():
        for c in '0123':
            t=tail+c
            if not rich(t):continue
            key=t[-7:];v=m+int(c)+1
            if v>nxt.get(key,-1):nxt[key]=v
    best=nxt;res[L]=max(best.values())
print('most nodes of a rich word by letters:',{L:res[L] for L in (15,19,20)})
print('20 letters needed for 75:',res[19]<75,'; most nodes in 6 letters',6*4,'; 75-24 =',75-24)
# inner letters of X' (14 letters) : 8 ; smaller colour of a word with n nodes and at most 3 edges per node: ceil((n-1)/3)
import math
print('n=26:',math.ceil(25/3),' n=51:',math.ceil(50/3))
