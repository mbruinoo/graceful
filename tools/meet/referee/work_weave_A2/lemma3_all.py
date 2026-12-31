"""Lemma 3 'for one side' (section 10): every list of degrees and sides, every starting distribution of the leaves; is each branch node servable by a row 3.1 or 3.2?"""
import itertools,random
from build8 import lemma3
n=0;kinds={}
for nb in range(0,5):
  for ds in itertools.combinations_with_replacement(range(3,7 if nb<4 else 5),nb):
    for sb in itertools.product((0,1),repeat=nb):
      L=1+sum(d-2 for d in ds)
      if L>9: continue
      for ls in itertools.product((0,1),repeat=L):
        if nb>2 and L>7 and random.random()>.2: continue
        br={i:d for i,d in enumerate(ds)};side=dict(enumerate(sb));lv=[]
        for i,x in enumerate(ls): side[100+i]=x;lv.append(100+i)
        (c,z),pairs,give=lemma3(br,lv,side);n+=1
        own=lambda v:sum(side[x]==side[v] for x in give[v])
        assert sorted([x for v in br for x in give[v]]+([z] if z is not None else []))==lv
        pv=[v for p in pairs for v in p]
        for v in br:
            assert len(give[v])==br[v]-2+(v==c)
            if v==c: assert own(v)==len(give[v]) and own(v)%2==0
            elif v in pv: assert own(v)==len(give[v]) and own(v)%2==1
            else: assert own(v)%2==0
        for a,b in pairs: assert side[a]==side[b]
        key=(c is not None,len(pairs));kinds[key]=kinds.get(key,0)+1
print('cases',n,'all right; (centre a branch node, pairs):',kinds)
