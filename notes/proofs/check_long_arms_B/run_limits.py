"""trees exactly on the limits, and large nested ones"""
import sys
src=open(__file__.replace('run_limits','run_tests')).read().split("stat=collections.Counter(); rng={}")[0]
exec(src)
from pieces import Stuck
def minarm():
    """start of at least 12 letters and exactly 25..26 nodes, rest exactly 32 nodes"""
    while True:
        st=rword(25,random.choice([(3,3,1,0.2),(1,3,0,0),(2,5,0,0),(4,3,1,0)]))
        rs=mword(32,exact=True,wts=random.choice(W[:4]))
        w=st+rs; k=len(st)
        if k%2==0 and k>=12 and size(st)<=26 and size(rs)==32 and no000(w) and k in long_cuts(w): return LongArm(w,k), size(st)
def limits():
    for n in range(26,31):
        T=Stretch(mword(n,exact=True),random.choice(['first','last']))
        for q in range(T.c[0]): T.lab_place(q); stat['S all places at 26..30']+=1
    for bs in (26,26,27,28,30,34,40):
        B=Stretch(mword(bs,exact=True),'last'); T=Stretch(mword(26,exact=True),'last')
        Z=mword(max(44,bs+18),exact=True)
        G=Graft(T,B,Z)
        for e in range(5): G.lab_depth(e); stat[f'G Z=max(44,B+18), m={G.used_m}']+=1
    for i in range(12):
        X,sa=minarm(); Y,sb=minarm()
        for Gm in (Stretch(mword(26,exact=True),'last'),):
            _,_,_,kind,(o,r)=final(Gm,X,Y); stat['F smallest arms, order '+kind]+=1
    n=0
    while n<25:
        X,_=minarm(); Y=Stretch(mword(random.choice([32,32,40,60]),exact=True),'first')
        try: H=Hung(mword(32,exact=True),X,Y)
        except AssertionError as ex:
            if str(ex)!='condition': raise
            continue
        n+=1
        for q in range(H.K+1): H.lab_place(q); stat['H R=32, all places']+=1
def note(k,n): print(k,n,'nodes: right',f'{time.time()-t:.0f}s',flush=True)
def large():
    while time.time()-t<LIMIT:
        h=random.choice((3,4,5))
        T=tree_G(h,120)
        if isinstance(T,Graft) and len(T.nodes)>=900:
            T.lab_depth(random.randrange(5)); stat['large G']+=1; span('large G',len(T.nodes)); note('graft',len(T.nodes))
        T=mk_H(random.choice([3,4]),False)
        if len(T.nodes)>=700:
            T.lab_place(random.randrange(T.K+1)); stat['large H']+=1; span('large H',len(T.nodes)); note('hung',len(T.nodes))
        nodes,edges,res,kind,_=final(gadget(),arm(600,2000),arm(200,2000))
        stat['large F']+=1; span('large F',len(nodes)); note('final '+kind,len(nodes))
stat=collections.Counter(); rng={}; t=time.time(); random.seed(int(sys.argv[2])); LIMIT=float(sys.argv[3]); stuck=0
try:
    {'limits':limits,'large':large}[sys.argv[1]]()
except Stuck as ex: stuck+=1; print('stuck',ex)
print(sys.argv[1],sys.argv[2],'piece search gave up:',stuck,dict(stat),rng,f'{time.time()-t:.0f}s')
