# every spine node has an arm AND at least one leaf, spine >= 2: is there always a labelling with a gap?  allone.py N...
import sys
from small_words import words
from ex import run
from collections import Counter
for n in map(int,sys.argv[1:]):
    W=[w for s in range(2,n//4+1) for w in words(n,s) if min(k for k,_ in w)>=1 and w<=w[::-1]]
    o=run([('F',w) for w in W],20000000,1);r=run([('R',w) for w in W],3000000,1)
    print(n,len(W),'any gap labelling:',dict(Counter(o)),'none:',[w for w,x in zip(W,o) if x=='0'][:5],'open:',[w for w,x in zip(W,o) if x=='?'][:5],'| one ring for the whole word:',dict(Counter(r)),flush=True)
