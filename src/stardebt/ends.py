"""Rule S plus "the edge of length 1 or of length n-1 stays", on large trees. python3 ends.py seconds procs
For each tree: a few cutting orders; first with length 1 staying throughout, then with n-1 throughout, then either at each cut."""
import sys, os, time, random, multiprocessing as mp
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'slicesat.py')).read().split('def one(')[0])
def mixed(direct,via,s):          # the 16-node exception is mixed(1,3,2): stars joined to one centre, directly or through a node
    E=[];i=1
    for h,m in ((1,direct),(2,via)):
        for _ in range(m):
            p=0
            for _ in range(h): E.append((p,i));p=i;i+=1
            for _ in range(s): E.append((p,i));i+=1
    return mk(E)
TREES={f'mixed{d}-{v}-{s}':(lambda d=d,v=v,s=s:mixed(d,v,s)) for d,v,s in
       [(1,4,2),(2,3,2),(1,5,2),(2,5,2),(1,3,3),(2,4,3),(1,6,2),(3,3,2),(1,3,4),(1,8,2),(4,4,2),(1,6,3),(2,8,2),(1,10,2),(5,5,3),(1,14,2)]}
for a in 'sp2:10 sp3:7 sp4:5 bin:22 comb2:8 comb3:6 comb4:5 sj2:7 sj3:5 sj2h:5 rand:1 rand:2 rand:3 sp2:18 sp3:13 comb2:13 rand45:1 rand45:2 comb4:8 sp4:11 sj3:10 sj2h:10 comb3:11 sp2:24 sp3:16 comb2:17 bin:31 bin:47 sp3:19 sp2:29 comb3:15'.split():
    fam,m=a.split(':');TREES[a]=(lambda fam=fam,m=m:FAM[fam](int(m)))
def one(name,q):
    adj=TREES[name]();rng=random.Random(1);seqs=[order(adj,rng)[0] for _ in range(3)]
    for ex in (('short',),('long',),('end',)):
        for k,s in enumerate(seqs):
            r,f=solve(adj,s,extra=ex)
            if r: q.put((len(adj),ex[0],k));return
    q.put((len(adj),None,3))
if __name__=="__main__":
    T=float(sys.argv[1]);P=int(sys.argv[2]);jobs=sys.argv[3:] or list(TREES);run={}
    while jobs or run:
        while jobs and len(run)<P:
            j=jobs.pop(0);q=mp.Queue();p=mp.Process(target=one,args=(j,q));p.start();run[j]=(p,q,time.time())
        time.sleep(.5)
        for j,(p,q,t) in list(run.items()):
            if not q.empty():
                n,ex,k=q.get();print(j,n,f'YES {ex} stays (order {k+1})' if ex else 'NO on these 3 orders',f'{time.time()-t:.0f}s',flush=True);del run[j]
            elif time.time()-t>T: p.kill();print(j,len(TREES[j]()),'undecided',flush=True);del run[j]
