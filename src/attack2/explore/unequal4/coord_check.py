import sys, random
sys.path.insert(0,'.')
from collections import Counter, defaultdict
from lib import *
from rules import *
def mycheck(J, sizes, m, E):
    E=[tuple(e[:2]) for e in E]
    if len(E)!=m: return "count"
    V=set(x for e in E for x in e)
    if V!=set(range(m+1)): return "labels"
    if sorted(abs(a-b) for a,b in E)!=list(range(1,m+1)): return "lengths"
    adj=defaultdict(list)
    for a,b in E: adj[a].append(b); adj[b].append(a)
    if len(adj[0])!=J: return "centre degree"
    got=[]
    for v in adj[0]:
        prev,cur=0,v
        for _ in range(3):
            if len(adj[cur])!=2: return "stem"
            nxt=[x for x in adj[cur] if x!=prev][0]; prev,cur=cur,nxt
        lv=[x for x in adj[cur] if x!=prev]
        if any(len(adj[x])!=1 for x in lv): return "leaf"
        got.append(len(lv))
    if sorted(got)!=sorted(sizes): return "sizes"
    # growth: longest first, each edge exactly one new vertex, start from the two ends of the longest
    seen=set()
    for a,b in sorted(E,key=lambda e:-abs(e[0]-e[1])):
        if not seen: seen|={a,b}; continue
        if (a in seen)==(b in seen): return "growth"
        seen|={a,b}
    return True
rnd=random.Random(7); st=Counter()
m,E,got=deal(core_odd(5),assign=concat(odd_rows(core_odd(5),odd_rule([4,3,3,2,2],2,2)[2]))); print(E[:3], mycheck(5,[4,3,3,2,2],m,E))
for _ in range(300):
    J=rnd.choice(range(5,152,2)); k=(J-1)//2; C=core_odd(J)
    vals=rnd.sample(range(2,30),rnd.randint(1,min(5,k+1)))
    pairs=[rnd.choice(vals) for _ in range(k)]; c=rnd.choice(vals)+rnd.randint(0,10)
    sz=[c]+pairs+pairs
    for name,rule in (("U6",odd_rule),("U6full",star_rule)):
        r=rule(sz,2,k)
        if r is None: st[name,"n/a"]+=1; continue
        try:
            rows=odd_rows(C,r[2]) if name=="U6" else None
        except Exception as e: rows=None
        if rows is None: continue
        m,E,got=deal(C,assign=concat(rows)); st[name,mycheck(J,sz,m,E)]+=1
print(st)
st=Counter()
for _ in range(300):
    J=rnd.choice(range(5,152,2)); k=(J-1)//2; C=core_odd(J)
    vals=rnd.sample(range(2,30),rnd.randint(1,min(5,k+1)))
    pairs=[rnd.choice(vals) for _ in range(k)]
    sz=[rnd.choice(range(2,12))]+pairs+pairs
    r=star_rule(sz,2,k)
    if r is None: st["star n/a"]+=1; continue
    m,E,got=deal(C,assign=[x for x in [interleave(C,*r)]][0] if False else concat([interleave(C,*r)])); st["star",mycheck(J,sz,m,E)]+=1
ev=stored("a4even/certs_A4even.jsonl")
for _ in range(150):
    J=rnd.choice([8]+list(range(14,201,2))); C=ev.get(J) or core_even(J)
    if not C: st["nocore"]+=1; continue
    Ns=sorted(set([J]+[rnd.choice([1]+list(range(4,J+1,2))) for _ in range(rnd.randint(0,4))]))
    vals=sorted(rnd.sample(range(2,30),len(Ns)),reverse=True)
    sz=[];prev=0
    for N,v in zip(Ns,vals): sz+=[v]*(N-prev); prev=N
    m,E,got=deal(C,assign=concat(even_rows(C,sz))); st["U7",mycheck(J,sz,m,E)]+=1
print(st)
