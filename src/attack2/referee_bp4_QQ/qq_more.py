import json, itertools, sys
import qq_check as Q
# (a) transcription vs json
J=json.load(open('../explore/bp4/fam_K1mod4.json'))
jb={(p,)+tuple(r) for p,*r in J['blocks']}
mine={('e',)+r for r in Q.EVEN}|{('o',)+r for r in Q.ODD}
print("table == json:", jb==mine, J['K0'],J['D'])
# (b) negative controls: perturb one block, expect failure at i=0..3
bad=0
orig_e=list(Q.EVEN)
for idx in range(13):
    Q.EVEN[:]=orig_e; r=list(orig_e[idx]); r[1]+=1; Q.EVEN[idx]=tuple(r)
    try: Q.check(2); print("NOT detected",idx)
    except AssertionError: bad+=1
Q.EVEN[:]=orig_e
print("perturbations detected:",bad,"/13")
# (c) i=-1 (K=9): block lengths / validity
try: Q.check(-1); print("i=-1 passes?!")
except (AssertionError,Exception) as e: print("i=-1 fails:",type(e).__name__,e)
# (d) crossing bound: all endpoint pairs within a category cross (if ever) at i* <= bound
def lin(c,a): return (c,a)
cats={}
def add(cat,*fs): cats.setdefault(cat,[]).extend(fs)
K=(13,4)
for part,fam in (('e',Q.EVEN),('o',Q.ODD)):
    for s,v,n,a,b,c in fam:
        S=(s,a);V=(v,b);Nn=(n,c)
        add('src',S,(s+n-1,a+c))
        add('tgt'+part,V,(v+n-1,b+c))
        lo=(v-s-n+1,b-a-c); hi=(v-s+n-1,b-a+c)
        add('dis'+part,lo,hi)
        assert n>=1 and c>=0       # lengths>=1 for all i>=0
        assert all(x%2==0 for x in (a,b,c)) # parity of every endpoint constant in i
mult=lambda k,x:(k*x[0],k*x[1]); ad=lambda x,y:(x[0]+y[0],x[1]+y[1])
def Kp(c,m): return ad((c,0),mult(m,K))
add('src',(0,0),(0,0),Kp(4,1),Kp(2,1),Kp(4,1),Kp(2,3),Kp(4,3),Kp(2,4))
add('tgto',(3,0),(4,0),Kp(2,1),Kp(1,2),Kp(6,2),Kp(3,3))
add('tgte',(5,0),K,Kp(2,2),Kp(4,2),Kp(4,3),Kp(2,4))
add('diso',mult(-1,K),Kp(1,1),(1,0),Kp(2,-1))
add('dise',mult(-1,K),K,(0,0),(-3,0),Kp(-2,1))
mx=0
for cat,fs in cats.items():
    for (c1,a1),(c2,a2) in itertools.combinations(fs,2):
        if a1!=a2:
            # cross at i*=(c2-c1)/(a1-a2); order is constant for i > i*
            mx=max(mx,(c2-c1)/(a1-a2))
print("max crossing index among same-category endpoints:",mx)
