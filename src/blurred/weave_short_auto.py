"""WEAVE_SHORT.md, Lemma 10: the finite check behind the exchange lemma, for every number of digits at once.
Reads the digits of a, b, h from the lowest; follows the SET of all states (borrows and carries) that some choice of the free digits can reach.
Every third digit is a marked digit. Expected: the set is never empty; at the end the wanted state is in it; there are windows good for all separations."""
import itertools,time
from functools import lru_cache
from weave_short import step
I=list(itertools.product(range(3),repeat=3));ST={};LS=[];TR={}      # input digit triple (a,b,h)
SEP=[('v',i,v) for i in range(4) for v in range(3)]+[('p',1,0),('p',2,1),('p',3,0),('p',3,2)]
def idx(s):
    if s not in ST: ST[s]=len(LS);LS.append(s)
    return ST[s]
def tr(i,inp,r):
    """r: 'free' digit, 'marked' digit, or marked digit with one separation: value i is not v / values i and j differ"""
    if (i,inp,r) not in TR:
        m=0
        for t,D in step(LS[i],*inp,r!='free'):
            x1,y1,x2,y2=D[:4];e=(x1,(y2-1)%3,x2,(y1-1)%3)
            if r in('free','marked') or (e[r[1]]!=r[2] if r[0]=='v' else e[r[1]]!=e[r[2]]): m|=1<<idx(t)
        TR[i,inp,r]=m
    return TR[i,inp,r]
def img(S,inp,r):
    m=0
    while S: l=S&-S;m|=tr(l.bit_length()-1,inp,r);S^=l
    return m
t0=time.time();s0=1<<idx((0,)*7);seen={(s0,0)};fr=[(s0,0)]
while fr:
    S,ph=fr.pop()
    for inp in I:
        T=img(S,inp,'marked' if ph==2 else 'free');assert T,'empty set'
        if (T,(ph+1)%3) not in seen: seen.add((T,(ph+1)%3));fr.append((T,(ph+1)%3))
A=[]
for s in sorted({s for s,p in seen if p==0},key=lambda s:s.bit_count()):
    if not any(m&~s==0 for m in A): A.append(s)
print('(1) %d states, %d sets, none empty; %d smallest sets after a marked digit'%(len(LS),len(seen),len(A)))
n=0
for S in A:
    for i in I:
        S1=img(S,i,'free')
        for j in I:
            T=img(S1,j,'free');F={LS[t][:3] for t in range(len(LS)) if T>>t&1 and LS[t][3:]==(0,0,0,0)}
            for oa,ob,oh in itertools.product((0,1),repeat=3):
                a,b,h=(i[z]+3*j[z]+9*o for z,o in((0,oa),(1,ob),(2,oh)))
                # number/w lies in [a/9,(a+1)/9).  Used: a in [q,3q+w/18), b in [5w/9,13w/9), |a-b| <= w/4, h and g=b+h-a in [6w/9,12w/9)
                if 4<=a<=13 and 5<=b<=12 and abs(a-b)<=3 and 6<=h<=11 and any(6<=b+h-a+c<=11 for c in(-1,0,1)): n+=1;assert (ob,oa,oh) in F,(a,b,h)
print('(2) end state reached in all %d cases'%n)
good=[]
for w in itertools.product([i for i in I if i[0]==1],repeat=3):
    if all(any(m&~T==0 for m in A) for S in A for T0 in [img(img(S,w[0],'free'),w[1],'free')] for r in SEP for T in [img(T0,w[2],r)]): good.append(w)
print('(3) windows with a-digits 1,1,1 good for all %d separations: %d of 729, for example %s; %.0f s'%(len(SEP),len(good),good[:1],time.time()-t0))
# (4) the five highest digits of a changed edge: z at one end, free digits; the other end t shall give a sum u+t in [5w/9,13w/9)
def T(z,inv): d=[z//3**j%3 for j in range(5)];return [sum((a+(-e if inv else e))%3*3**j for j,(a,e) in enumerate(zip(d,D))) for D in itertools.product((1,2),repeat=5)]
ok=lambda t,u:5*243<=9*(u+t) and 9*(u+t+2)<=13*243
assert all(any(ok(t,u) for t in T(z,i)) for i in(0,1) for z in range(243) for u in range(int(.29*243),int(.81*243)+1))
assert all(any(ok(t,u) for t in T(z,i)) for i in(0,1) for z in range(int(.4*243),int(.6*243)+1) for u in range(-1,int(.9*243)+1))
assert all(any(.1*243<t<.9*243-1 for t in T(z,0)) for z in range(243))
print('(4) highest digits: possible for u in [0.29,0.81], any z; and for z in [0.4,0.6], u in [0,0.9]')
