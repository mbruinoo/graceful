# tosave.py: kills.txt and the found P lines (30 dots and more) as rows for the scratch store
import sys,json,glob
for l in open('kills.txt'):
    q=[x.strip() for x in l.split(' | ')]
    if len(q)>=3: print(json.dumps({'kind':'kill','data':{'rule':q[0],'counterexample':q[1],'command':' | '.join(q[2:])}}))
seen=set()
for f in sorted(glob.glob('out/*.ok')+['out/B1','out/B2','out/G1','out/L1','out/M1']):
    for l in open(f):
        if not l.startswith('FOUND'): continue
        p=l.split('|');t=p[1].strip();o=p[2].split()
        if len(o)<30 or t in seen: continue
        seen.add(t);print(json.dumps({'kind':'line','tree':t,'n':len(o),'data':{'root':0,'line':' '.join(o),'why':'P(T, root): root on slot 0, every leaf class comes off alone or in a true pair, the rest graceful (not nec. buildable)'}}))
