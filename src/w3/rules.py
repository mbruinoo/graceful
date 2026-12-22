# rules.py N : which rule for choosing y from the shape works for every T on N nodes with deg v >= 3, T no star at v.  Uses ../count/out/r(N-1): I > 0 at (T - y, v, p)
import sys; from collections import defaultdict,Counter; from yall import code; from plant import trees,parse
n=int(sys.argv[1]); zero=set()
for l in open('../count/out/r%d'%(n-1)):
    t=l.split()
    if t[7]!='0' and int(t[2])>=3 and t[13]=='0': zero.add(t[6])
def norm(ch,u,y,p): return ('[' if u==p else '(')+''.join(sorted(norm(ch,w,y,p) for w in ch[u] if w!=y))+(']' if u==p else ')')
R=defaultdict(lambda:[0,0,None]); tot=0
for t in trees(n):
    ch=parse(t)
    if len(ch[0])<3 or t=='('+'()'*(n-1)+')': continue
    tot+=1; m=len(ch); par=[0]*m; dep=[0]*m; arm=[0]*m
    for u in range(m):
        for w in ch[u]: par[w]=u; dep[w]=dep[u]+1; arm[w]=w if u==0 else arm[u]
    Y=[y for y in range(1,m) if not ch[y] and par[y]!=0]; lv=[sum(not ch[c] for c in ch[u]) for u in range(m)]
    size=Counter(arm[1:]); al=Counter(arm[y] for y in Y)
    F={'deepest leaf':lambda y:dep[y],'shallowest leaf':lambda y:-dep[y],'on the node with most leaves':lambda y:lv[par[y]],'on the node of largest degree':lambda y:len(ch[par[y]]),
       'smallest arm':lambda y:-size[arm[y]],'largest arm':lambda y:size[arm[y]],'arm with most leaves':lambda y:al[arm[y]],'on the node with fewest leaves':lambda y:-lv[par[y]],
       'most leaves, then deepest':lambda y:(lv[par[y]],dep[y]),'parent has another branch, else any':lambda y:len(ch[par[y]])>1}
    good={y:norm(ch,0,y,par[y]) not in zero for y in Y} if zero else dict.fromkeys(Y,True)
    for k,f in F.items():
        b=max(map(f,Y)); c=[good[y] for y in Y if f(y)==b]
        if not all(c): R[k][0]+=1; R[k][2]=t
        if not any(c): R[k][1]+=1
    if not any(good.values()): R['ANY LEAF'][0]+=1
    if not all(good.values()): R['EVERY LEAF'][0]+=1
print(n,'trees',tot,'zero rows',len(zero),'|',*[f'{k}: {a} fail ({b} for every tie) {t};' for k,(a,b,t) in R.items()])
