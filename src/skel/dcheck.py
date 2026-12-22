# dcheck.py TESTS : the cut rule with sets, carried out: random graceful lines L (v on 0, throat, any node w) and B (root b on slot |B|-1-t), joined by the arc w-b; is the result graceful, v on 0, and does y come off alone?  Shares no code with dsplit.
import random,sys; R=random.Random(11)
def line(n):
    while 1:
        E=[(a,a+l) for l in range(1,n) for a in [R.randint(0,n-1-l)]]; g=[[] for _ in range(n)]
        for a,b in E: g[a].append(b); g[b].append(a)
        s={0}; q=[0]
        while q:
            for y in g[q.pop()]:
                if y not in s: s.add(y); q.append(y)
        if len(s)==n: return E
good=lambda E:sorted(b-a for a,b in map(sorted,E))==list(range(1,len(E)+1)) and {q for e in E for q in e}==set(range(len(E)+1))
def clean(E):   # leaves that come off alone
    n=len(E)+1; return [y for y in range(n) if sum(y in e for e in E)==1 and good([(a-(a>y),b-(b>y)) for a,b in E if y not in (a,b)])]
pool={n:[line(n) for _ in range(150 if n<8 else 60)] for n in range(2,10)}
done=0; ny=[0,0]; T=int(sys.argv[1]); mx=0
while done<T:
    L=R.choice(pool[R.randint(2,9)]); lo=max(min(e) for e in L); hi=min(max(e) for e in L)
    if lo>=hi: continue
    n=len(L)+1; w=R.randrange(n); t=lo-w if w<=lo else w-hi; m=R.randint(1,9)
    if t>=m: continue
    B=[] if m==1 else R.choice(pool[m])
    if R.random()<.5: B=[(m-1-a,m-1-b) for a,b in B]
    b=m-1-t; put=(lambda q:lo+1+q) if w<=lo else (lambda q:lo+m-q); up=lambda q:q+m if q>lo else q
    G=[(up(a),up(c)) for a,c in L]+[(put(a),put(c)) for a,c in B]+[(up(w),put(b))]; assert good(G); C=set(clean(G)); done+=1; mx=max(mx,n+m)
    for y in clean(L):
        if y not in (0,w) and not (w<y<=lo if w<=lo else hi<=y<w): assert up(y) in C; ny[0]+=1
    for y in clean(B) if m>1 else []:
        if y<b: assert put(y) in C; ny[1]+=1
print('joined and checked',done,'wrong 0; y in L',ny[0],', y in B',ny[1],'; largest',mx,'nodes')
