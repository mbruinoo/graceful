# fatpic.py: smallest tree with v on slot 0 and two legs of 2 nodes (centre c, end e) at v that form an F-set; prints the line and its blow-up for t = 2, both checked graceful.
# Lines are written longest bracket first as "length: slot-slot".  Condition F and the blow-up are written here again from the definition, sharing no code with fat.cpp.
import itertools
def lines(m):                      # all graceful lines as lists a[d] = left slot of the bracket of length d
    def rec(d,comp,a):
        if d==0: yield dict(a);return
        for x in range(m-d):
            if comp[x]!=comp[x+d]:
                c=comp[x];yield from rec(d-1,[comp[x+d] if k==c else k for k in comp],a+[(d,x)])
    yield from rec(m-1,list(range(m)),[])
def F(L,m,D):
    r=0;inn=[];c={}
    for d in range(1,m):
        x,y=L[d],L[d]+d;i=(x in D)+(y in D);c[d]=(sum(x<z<y for z in D),r)
        if i==2: inn.append(d)
        r+=i>0
    if len(inn)%2: return False
    second=set(inn[1::2])
    return all(b==a+1 for a,b in zip(inn[::2],inn[1::2])) and all(k==q-(d in second) for d,(k,q) in c.items())
def blow(L,m,D,t):
    pos={};n=0
    for s in range(m):
        k=t if s in D else 1;pos[s]=list(range(n,n+k));n+=k
    E=[]
    for d in L:
        a,b=pos[L[d]],pos[L[d]+d]
        E+=list(zip(a,b[::-1])) if len(a)==len(b)==t else [(p,q) for p in a for q in b]
    return n,sorted(((q-p,p,q) for p,q in E),reverse=True)
def find():
    for m in range(5,10):
        for L in lines(m):
            adj={s:[] for s in range(m)}
            for d,x in L.items(): adj[x].append(x+d);adj[x+d].append(x)
            legs=[(c,[e for e in adj[c] if e][0]) for c in adj[0] if len(adj[c])==2 and len(adj[[e for e in adj[c] if e][0]])==1]
            for p,q in itertools.combinations(legs,2):
                D={*p,*q}
                if F(L,m,D): return m,L,D
m,L,D=find();print('D =',sorted(D),'on',m,'slots');print('  '.join(f'{d}: {L[d]}-{L[d]+d}' for d in sorted(L,reverse=True)))
n,E=blow(L,m,D,2);print('t = 2,',n,'slots');print('  '.join(f'{d}: {p}-{q}' for d,p,q in E));print('graceful:',[e[0] for e in E]==list(range(n-1,0,-1)))
