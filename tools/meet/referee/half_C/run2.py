"""Awkward and random trees, the whole of sections 5-9 at finite size."""
import sys,time,random,math
from half_c import build
rnd=random.Random(5)
class T:
    def __init__(s): s.p=[-1]
    def add(s,v): s.p.append(v); return len(s.p)-1
    def path(s,v,k):
        for _ in range(k): v=s.add(v)
        return v
def cater(t,v,spine,leaves,br=1,pathy=False):
    """piece: a path of `spine` nodes, `leaves(j)` light branches of br nodes at each"""
    for j in range(spine):
        v=t.add(v)
        for _ in range(leaves(j)):
            c=t.add(v)
            if pathy: t.path(c,br-1)
            else:
                for _ in range(br-1): t.add(c)
def fam():
    t=T(); [cater(t,0,8,lambda j:5) for _ in range(80)]; yield '80 equal caterpillars',t.p,dict(X=60,h=7)
    t=T(); [cater(t,0,rnd.randint(6,14),lambda j:rnd.randint(0,8)) for _ in range(90)]; yield '90 mixed caterpillars',t.p,dict(X=150,h=9)
    t=T(); [cater(t,0,8,lambda j:rnd.choice([2,3,4]),3) for _ in range(60)]; yield '60, stars of 3 as branches (nu>0)',t.p,dict(X=130,h=7)
    t=T(); [cater(t,0,8,lambda j:(2 if i%2 else 6),(4 if i%2 else 1),True) for i in range(70)]; yield '70, two kinds of piece, branch sizes 4 and 1',t.p,dict(X=130,h=7)
    t=T(); cater(t,0,20,lambda j:60); [cater(t,0,8,lambda j:5) for _ in range(70)]; yield 'one piece with a third of the contacts',t.p,dict(X=1300,h=7,rich=.05)
    t=T(); cater(t,0,6,lambda j:600); [cater(t,0,10,lambda j:1) for _ in range(60)]; yield 'one piece with nearly all contacts',t.p,dict(X=4000,h=7,rich=.05)
    t=T(); a=0
    for i in range(5):
        a=t.add(a)
        for _ in range(16): cater(t,a,8,lambda j:4)
    yield 'five cut nodes in a path, 16 pieces each',t.p,dict(X=60,h=7)
    t=T(); [cater(t,0,8,lambda j:4) for _ in range(70)]; [t.add(0) for _ in range(900)]; yield '70 pieces and 900 leaves at the cut node',t.p,dict(X=60,h=7)
    t=T(); [cater(t,0,8,lambda j:9 if j==0 else 2) for _ in range(80)]; yield '80, contacts at the first node',t.p,dict(X=60,h=7)
    t=T(); [cater(t,0,9,lambda j:6 if j%2 else 0) for _ in range(80)]; yield '80, all hubs of one colour in a piece',t.p,dict(X=60,h=7)
    t=T(); [t.path(0,45) for _ in range(45)]; yield 'spider, 45 legs of 45 (bare row)',t.p,dict(X=60,h=3)
    t=T(); [cater(t,0,8,lambda j:5) for _ in range(90)]; yield '90 equal, padded by local branches',t.p,dict(X=60,h=7,eta=.15)
    # Theorem 2 only
    t=T(); [t.add(0) for _ in range(2500)]; yield 'star',t.p,dict(X=200,h=8,mode='solo')
    t=T(); [[t.add(a) for _ in range(49)] for a in [t.add(0) for _ in range(50)]]; yield '50 stars of 50',t.p,dict(X=120,h=8,mode='solo')
    t=T(); t.path(0,2500); yield 'path',t.p,dict(X=200,h=8,mode='solo')
    t=T(); [t.add(0) for _ in range(1000)]; e=t.path(0,100); [t.add(e) for _ in range(1400)]; yield 'two brooms joined',t.p,dict(X=200,h=8,mode='solo')
    t=T(); [t.add(0) for _ in range(1000)]; e=t.path(0,100); [t.add(e) for _ in range(1400)]; yield 'two brooms joined, not cut',t.p,dict(X=9999,h=8,mode='solo')
    for k in range(3):
        n=2500; yield 'random recursive %d'%k,[-1]+[rnd.randrange(v) for v in range(1,n)],dict(X=300,h=10,mode='solo')
    for k in range(3):
        n=2500; yield 'random, parent among last 20 (%d)'%k,[-1]+[rnd.randrange(max(0,v-20),v) for v in range(1,n)],dict(X=300,h=10,mode='solo')
fmt=lambda v:'%.3g'%v if isinstance(v,float) else str(v)
if __name__=='__main__':
    part,of=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,1)
    for no,(name,p,kw) in enumerate(fam()):
        if no%of!=part: continue
        t0=time.time(); kw.setdefault('w',.1)
        try: i=build(p,**kw)
        except AssertionError as e: print('##',name,'FAILED',e,flush=True); continue
        i={k:(float(v) if hasattr(v,'dtype') else v) for k,v in i.items()}
        print('##',name,'(%.0fs)'%(time.time()-t0)); print('  ',', '.join(k+'='+fmt(v) for k,v in i.items()),flush=True)
