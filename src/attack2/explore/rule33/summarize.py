import pickle,sys,re
from collections import defaultdict
rows=pickle.load(open(sys.argv[1],'rb'))
def kind(name): return re.sub(r'#\d+','',name)
fam=defaultdict(list)
for r in rows: fam[(kind(r[0]),r[1])].append(r)
for (k,J),v in sorted(fam.items()):
    good=sorted(set(r[2] for r in v if r[4])); bad=[r for r in v if not r[4]]
    s='%-16s J=%2d cases=%4d obey=%4d maxruns=%3d maxhole=%3d maxlong=%2d'%(k,J,len(v),sum(r[4] for r in v),max(r[8] for r in v),max(r[9] for r in v),max(r[10] for r in v))
    if bad: s+='  firstbreak step %d..%d'%(min(r[5] for r in bad),max(r[5] for r in bad))+' '+','.join(sorted(set(r[7] for r in bad)))
    if good and bad: s+='  obeyM='+str(good)
    print(s)
