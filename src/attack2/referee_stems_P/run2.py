import random, sys
from refP import *
# (a) pairing checks
def check_F1(J):
    k=(J-1)//2; H=rng(k+1,3*k+1)
    lv=[F1(h,J) for h in H]
    return sorted(lv)==sorted(set(rng(1,4*k+2))-set(H)) and sorted(abs(l-h) for h,l in zip(H,lv))==rng(1,J)
def check_R(J):
    k=(J-1)//2; H=rng(k+1,3*k+1)
    pairs=[(h,l) for h in H for l in R(h,J)]
    cnt=Counter(h for h,l in pairs)
    okc=all(cnt[h]==(2 if h==J else 0 if h==J+1 else 1) for h in H)
    return okc and sorted(l for h,l in pairs)==sorted(set(rng(1,4*k+2))-set(H)) \
        and sorted(abs(l-h) for h,l in pairs)==rng(1,J)
bad=0
for J in range(5,3001,4):
    if not check_F1(J): bad+=1; print('F1 bad',J)
for J in range(7,3001,4):
    if not check_R(J): bad+=1; print('R bad',J)
print('pairings J<=3000 bad',bad)
# slot-pairing of F1 not needed in q=2 (delta is separate). Note Family 1 slots irrelevant.
# (b) hypotheses all odd J 5..4001, trees J<=801 M in 2..8 plus few
bad=0
for J in range(5,4002,2):
    h=hyps(J,core(J))
    if not all(h.values()): bad+=1; print('hyp',J,h)
print('hyps odd J 5..4001 bad',bad)
bad=0;n=0
for J in range(5,402,2):
    st=core(J)
    for M in list(range(2,9))+[13,30]:
        e,m=build(J,st,M); n+=1
        r=tree_check(e,m,J,4,M)
        if r: bad+=1; print('tree',J,M,r)
for J in range(403,802,2):
    st=core(J)
    for M in (2,3,7):
        e,m=build(J,st,M); n+=1
        r=tree_check(e,m,J,4,M)
        if r: bad+=1; print('tree',J,M,r)
print('trees',n,'bad',bad)
# (c) corruption
random.seed(1); rej=0; tot=0; hyprej=0; agree=0
for trial in range(1500):
    J=random.choice([5,7,9,11,13,15,19,23,27]); st=[list(x[:5])+[list(x[5])] for x in core(J)]
    typ=random.randrange(5); i=random.randrange(J); j=random.randrange(J)
    if typ==0: st[i][0],st[j][0]=st[j][0],st[i][0]
    elif typ==1: st[i][5][0]+=random.choice([-2,-1,1,2])
    elif typ==2: st[i][4],st[j][4]=st[j][4],st[i][4]
    elif typ==3: st[i][1],st[j][3]=st[j][3],st[i][1]
    else: st[i][2]+=random.choice([-1,1])
    st=[tuple(x[:5])+(x[5],) for x in st]
    if st==core(J): continue
    tot+=1
    hp=all(hyps(J,st).values())
    e,m=build(J,st,3)
    try: tr=tree_check(e,m,J,4,3)==''
    except Exception: tr=False
    if not hp: hyprej+=1
    if not tr: rej+=1
    if hp and not tr: print('LEMMA VIOLATION',J,typ)
    if hp==tr: agree+=1
print('corrupted',tot,'hyp-rejected',hyprej,'tree-rejected',rej,'agree',agree)
