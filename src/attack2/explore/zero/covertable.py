# Table for REPORT.md §3: for each failing pair D'(a,b,L), n <= 13, which one-gap theorem applies from some labelling.
import re
from collections import Counter
rows=[]
for f in ['cover_6_12.out','cover_13.out']:
    for l in open(f):
        if '|' not in l: continue
        head,res=l.split('|'); t=list(map(int,head.split())); v,N=t[0],t[1]; E=list(zip(t[2::2],t[3::2]))
        a=sum(1 for x,y in E if x==1); b=sum(1 for x,y in E if x==2); L=N-3-a-b
        P=int(re.search(r' P (\d+)',res).group(1)); tm=int(re.search(r'least t (-?\d+)',res).group(1))
        rows.append((N,a,b,L,P>0,tm))
for r in rows: print("n=%d D'(%d,%d,L=%d): parity cut %s; least clean-cut t %d -> legs k >= %d" % (r[0],r[1],r[2],r[3],'yes' if r[4] else 'no',r[5], 1 if r[4] else 2*r[5]+1))
print("pairs:",len(rows),"with parity cut:",sum(r[4] for r in rows),"| covered by neither:",sum(1 for r in rows if not r[4] and r[5]<0))
print("L>=2 pairs:",sum(1 for r in rows if r[3]>=2))
