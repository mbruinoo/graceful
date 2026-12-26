# the writer's rows (word a b status f...) in my format; graceful start rows (a=-1) are left out. Also: do found/none verdicts ever disagree with mine?
import sys,gzip
out=open(sys.argv[1],'w');mine={}
for fn in sys.argv[2].split(','):
    for l in open(fn):
        x=l.split();mine[(x[0],x[1],x[2],x[3])]=x[4]
his={}
for fn in sys.argv[3:]:
    for l in gzip.open(fn,'rt'):
        x=l.split();w=x[0]
        if x[1] =='-1' or len(x)<4:continue
        a,b,r=x[1:4];k={(0,0):'E',(1,0):'S',(0,1):'F',(1,1):'W'}[(int(a=='-3'),int(b=='-2'))]
        key=(w,k,'-' if a=='-3' else a,'-' if b=='-2' else b)
        if his.get(key)!='1':his[key]=r
        if r=='1':out.write(' '.join(key)+' 1 '+' '.join(x[4:])+'\n')
from collections import Counter
print('verdict pairs (his, mine) on the same row, None = not listed, i.e. none exists:')
c=Counter()
for k in set(his)|set(mine):
    if len(k[0])<=6:c[(his.get(k),mine.get(k))]+=1
print(dict(c))
