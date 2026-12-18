# Which labels r can sit at an end of a graceful labelling of the path P_n (labels 0..n-1)?
import sys
def ends(n):
    res=set()
    def rec(path,used,ds):
        if len(path)==n: res.add(path[0]); res.add(path[-1]); return
        for v in range(n):
            if v not in used and abs(v-path[-1]) not in ds:
                rec(path+[v],used|{v},ds|{abs(v-path[-1])})
    for s in range(n):
        if s not in res: rec([s],{s},set())
    return res
for n in range(1,int(sys.argv[1])+1):
    e=ends(n); print(n,'missing end labels:',sorted(set(range(n))-e))
