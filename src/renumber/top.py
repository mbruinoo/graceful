import sys,re,collections
# reads famj output; for each size, the largest covering j and examples
D=collections.defaultdict(list)
for l in sys.stdin:
    m=re.match(r'(\S+) n=(\d+) (\(v not largest\))? ?lines (\d+) ; one component serves every p from j=(-?\d+)(.*); connected from j=(\d+)',l)
    if m: D[int(m[2])].append((int(m[5]) if 'never' not in m[6] else 99,int(m[4]),int(m[7]),m[1]))
for n in sorted(D):
    r=sorted(D[n],reverse=True); print(n,len(r),"trees; covering j :",dict(collections.Counter(x[0] for x in r)),"; connecting j :",dict(collections.Counter(x[2] for x in r)))
    for x in r[:int(sys.argv[1]) if len(sys.argv)>1 else 3]: print("    j=%d lines %d conn %d %s"%x)
