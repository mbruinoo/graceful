# smallest.py FILE.. : the smallest unbuilt tree of each class in out/FILE.json
import json,sys
B={}
for f in sys.argv[1:]:
    for d in json.load(open('out/%s.json'%f)):
        if d['r']!='ok': B.setdefault(d['cls'],[]).append((d['n'],d['name'],d['info']))
for k,l in B.items(): l.sort(key=lambda x:x[:2]);print(k,len(l),*l[:3],sep='\n    ')
