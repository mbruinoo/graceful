"""WEAVE_SHORT.md, Lemma 10: the finite check behind the exchange of sums, for every number of digits at once.
Single states (borrows and carries), an argument of referee S1, programmed again here.
W2: all four carries 0.  W1: whatever the digits of (a,b,h), some free choice leads into W2.  W0: the same into W1.  Then: a marked digit leads from W2 into W0.
(First version, in git: sets of states, with the start state counted among the smallest sets; that gave the 54 and 43 which S1 could not find again.)"""
import itertools,time
from functools import lru_cache
from weave_short import step
I=list(itertools.product(range(3),repeat=3));t0=time.time();START=(0,)*7      # input digit triple (a,b,h)
SEP=[('v',i,v) for i in range(4) for v in range(3)]+[('p',1,0),('p',2,1),('p',3,0),('p',3,2)]
S={START};fr=[START]
while fr:
    s=fr.pop()
    for i in I:
        for n,_ in step(s,*i,False):
            if n not in S: S.add(n);fr.append(n)
@lru_cache(None)
def nx(s,i,M): return frozenset(n for n,_ in step(s,*i,M))
W2={s for s in S if s[3:]==(0,0,0,0)};W1={s for s in S if all(nx(s,i,False)&W2 for i in I)};W0={s for s in S if all(nx(s,i,False)&W1 for i in I)}
assert START in W0 and all(nx(s,i,True)&W0 for s in W2 for i in I)
print('(1) %d states; W0, W1, W2 have %d, %d, %d; free, free, marked digit: always W0 -> W1 -> W2 -> W0; the start is in W0'%(len(S),len(W0),len(W1),len(W2)))
n=0
for s in W0:
    for i in I:
        for j in I:
            F={u[:3] for m in nx(s,i,False) for u in nx(m,j,False) if u[3:]==(0,0,0,0)}
            for oa,ob,oh in itertools.product((0,1),repeat=3):
                a,b,h=(i[z]+3*j[z]+9*o for z,o in((0,oa),(1,ob),(2,oh)))
                # number/w lies in [a/9,(a+1)/9).  Used: a in [q,3q+w/18), b in [5w/9,13w/9), |a-b| <= w/4, h and g=b+h-a in [6w/9,12w/9)
                if 4<=a<=13 and 5<=b<=12 and abs(a-b)<=3 and 6<=h<=11 and any(6<=b+h-a+c<=11 for c in(-1,0,1)): n+=1;assert (ob,oa,oh) in F,(s,a,b,h)
print('(2) from every state of W0 two free digits reach the end state: %d cases'%n)
@lru_cache(None)
def sep(s,i,r):
    for n,D in step(s,*i,True):
        x1,y1,x2,y2=D[:4];e=(x1,(y2-1)%3,x2,(y1-1)%3)
        if n in W0 and (e[r[1]]!=r[2] if r[0]=='v' else e[r[1]]!=e[r[2]]): return True
    return False
def good(w):
    for s in W0:
        T={v for u in nx(s,w[0],False) for v in nx(u,w[1],False)}
        if not all(any(sep(v,w[2],r) for v in T) for r in SEP): return False
    return True
g=sum(good(w) for w in itertools.product([i for i in I if i[0]==1],repeat=3))
print('(3) windows with a-digits 1,1,1 good from every state of W0 for all %d separations: %d of 729; %.0f s'%(len(SEP),g,time.time()-t0))
# (4) the five highest digits of a changed edge: z at one end, free digits; the other end t shall give a sum u+t in [5w/9,13w/9)
def T(z,inv): d=[z//3**j%3 for j in range(5)];return [sum((a+(-e if inv else e))%3*3**j for j,(a,e) in enumerate(zip(d,D))) for D in itertools.product((1,2),repeat=5)]
ok=lambda t,u:5*243<=9*(u+t) and 9*(u+t+2)<=13*243
assert all(any(ok(t,u) for t in T(z,i)) for i in(0,1) for z in range(243) for u in range(int(.29*243),int(.81*243)+1))
assert all(any(ok(t,u) for t in T(z,i)) for i in(0,1) for z in range(int(.4*243),int(.6*243)+1) for u in range(-1,int(.9*243)+1))
assert all(any(.1*243<t<.9*243-1 for t in T(z,0)) for z in range(243))
print('(4) highest digits: possible for u in [0.29,0.81], any z; and for z in [0.4,0.6], u in [0,0.9]')
