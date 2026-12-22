"""Share of the exact slot sets that the cross-cut builder reaches.  Input: lines.cpp output (exact sets)."""
import sys,random,time
from crossbuild import build_slots
from minestat import read
fn=sys.argv[1]; M=int(sys.argv[2]); k=int(sys.argv[3]); budget=int(sys.argv[4]) if len(sys.argv)>4 else 50000; wide=len(sys.argv)>5 and sys.argv[5]=='wide'; K=int(sys.argv[6]) if len(sys.argv)>6 else 2
rows=list(read(fn)); random.Random(1).shuffle(rows)
tot=hit=0; t0=time.time(); miss=[]
for nm,f,slots in rows[:k]:
    S=[t for t in slots if t<=f-1-t]
    r=build_slots(nm,S,M,budget,wide,K)
    for t in S:
        tot+=1; hit+=r[t][0]
        if not r[t][0]: miss.append((nm,t,r[t][1]))
print('wide' if wide else 'path','K',K,'M',M,'branches',k,'slots (one of each mirror pair)',tot,'built',hit,'%.1f%%'%(100*hit/max(1,tot)),'time %.0fs'%(time.time()-t0))
for m in miss[:6]: print('  missed',m)
