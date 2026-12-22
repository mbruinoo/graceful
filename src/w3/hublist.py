# hublist.py k0 k1: the hub trees of ../count/w3hub.py (deg v = 3, 1 to 3 hubs of about k leaves), unmarked codes
import sys,itertools; sys.path.insert(0,'../count'); from mono import parse,enc
big=['(%s)','((%s))','(()(%s))','((%s)(%s))','(((%s)))','(%s(()))','((())(%s))','(%s(%s))','(((%s)(%s)))','((()())(%s))']; small=['()','(())','(()())','((()))','(%s)','((%s))']
seen=set()
for k in range(int(sys.argv[1]),int(sys.argv[2])):
    for b in big:
        for r in itertools.combinations_with_replacement(small,2):
            f=b+''.join(r); h=f.count('%s')
            if h>3: continue
            t=enc(parse('('+f%tuple('()'*max(1,k-i*2+(i==2)*3) for i in range(h))+')'))
            if t not in seen: seen.add(t); print(t)
