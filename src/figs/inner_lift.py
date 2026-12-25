"""Layout W of src/catpos/INNER4.md on one small caterpillar: two long pieces, one on each side of the short piece with v; the left one is stacked ABOVE the short piece, the right one below everything.
The table of layouts and the search for labellings come from src/catpos/inner4/layouts.py; the result is tested here from the definition. Output: figures/inner_lift.png. Drawing after inner_direct.py."""
import random,sys
sys.path.insert(0,"src/catpos/inner4")
from layouts import T as TABLE,labs,sizes
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
NAMES={"X":"left end","M":"long piece 1","B":"short piece with v","N":"long piece 2","Y":"right end"}; COL={"X":"#8a8a8a","M":"#2a6fb0","B":"#d1495b","N":"#b7791f","Y":"#3a9a5b"}
order,stack,J=TABLE["W"]; g=random.Random(3); found=None
XS=["11","101","0101","1101"]; MS=["101","1011","1001"]; BS=["101","011"]; NS=["1101","1011","0101","10101","0111"]; YS=["010101011","01010101","0101010101","010101110"]
def first(w,p,tries=40000):                       # one labelling of w with its first step on place p
    S=sizes(w); st=[]; le=[]; n=[tries]
    def go(i,us,su):
        n[0]-=1
        if n[0]<0: return None
        if i==len(w): return (tuple(st),tuple(le))
        k=i%2; X=[p] if i==0 else g.sample(range(S[k]),S[k])
        for x in X:
            if x<0 or x>=S[k] or (k,x) in us or (i and x+st[-1] in su): continue
            u=us|{(k,x)}; q=su|({x+st[-1]} if i else set())
            for y in ([None] if w[i]=="0" else g.sample(range(S[1-k]),S[1-k])):
                if y is not None and ((1-k,y) in u or x+y in q): continue
                st.append(x); le.append(y); r=go(i+1,u if y is None else u|{(1-k,y)},q if y is None else q|{x+y})
                if r: return r
                st.pop(); le.pop()
    return go(0,frozenset(),frozenset())
while not found:
    P=dict(zip(order,(g.choice(XS),g.choice(MS),g.choice(BS),g.choice(NS),g.choice(YS)))); w="".join(P[q] for q in order)
    if "000" in w: continue
    off={}; o=0
    for q in order: off[q]=o; o+=len(P[q])
    num={q:[sizes(P[q])[(s+off[q])%2] for s in (0,1)] for q in order}
    def val(L,q,i,kind,plus): s=(off[q]+i)%2; x=L[q][0][i]; return (x if kind=="p" else num[q][s]-1-x)+sum(num[r][s] for r in plus)
    def go(k,L):
        if k==len(J): return L
        a,ka,pa,b,kb,pb=J[k]; want=val(L,a,len(P[a])-1,ka,pa)
        if b=="Y": r=first(P[b],want); return {**L,b:r} if r else None
        c=[l for l in labs(P[b]) if val({b:l},b,0,kb,pb)==want]; g.shuffle(c)
        for l in c[:40]:
            r=go(k+1,{**L,b:l})
            if r: return r
    for l in g.sample(labs(P["X"]),min(60,len(labs(P["X"])))):
        found=go(0,{"X":l})
        if found: break
low=[0,0]; st=[0]*len(w); lf=[None]*len(w); blk=[q for q in order for _ in P[q]]
for q in stack:
    for i in range(len(P[q])):
        s=(off[q]+i)%2; st[off[q]+i]=found[q][0][i]+low[s]
        if found[q][1][i] is not None: lf[off[q]+i]=found[q][1][i]+low[1-s]
    low=[low[s]+num[q][s] for s in (0,1)]
n=sum(low); iv=off["B"]+1; pos=lambda s,p: p if s==0 else n-1-p; NUM=[pos(i%2,st[i]) for i in range(len(w))]; leaf=[None if q is None else pos(1-i%2,q) for i,q in enumerate(lf)]
arcs=[(NUM[i],NUM[i+1],COL[blk[i]] if blk[i]==blk[i+1] else "black") for i in range(len(w)-1)]+[(NUM[i],leaf[i],COL[blk[i]]) for i in range(len(w)) if leaf[i] is not None]
assert sorted(NUM+[q for q in leaf if q is not None])==list(range(n)) and sorted(abs(a-b) for a,b,_ in arcs)==list(range(1,n))
fig,(A,D)=plt.subplots(2,1,figsize=(16,10.6),gridspec_kw=dict(height_ratios=[1,2.4]))
def dot(ax,x,y,k,t,v=False): ax.plot(x,y,"o",ms=18,color=COL[k],mec="black" if v else COL[k],mew=2.6,zorder=3); ax.text(x,y,t,color="white",ha="center",va="center",fontsize=9.5,weight="bold",zorder=4)
for i in range(len(w)-1): same=blk[i]==blk[i+1]; A.plot([i,i+1],[0,0],color=COL[blk[i]] if same else "black",lw=2,ls="-" if same else (0,(2,2)),zorder=1)
for i in range(len(w)):
    if leaf[i] is not None: A.plot([i,i],[0,-1],color=COL[blk[i]],lw=2,zorder=1); dot(A,i,-1,blk[i],leaf[i])
    dot(A,i,0,blk[i],NUM[i],i==iv)
for q in order: A.text(off[q]+(len(P[q])-1)/2,.55,NAMES[q],ha="center",fontsize=11,weight="bold",color=COL[q])
A.text(iv-.27,-.45,"v",ha="center",fontsize=15,weight="bold"); A.set_xlim(-.7,len(w)-.3); A.set_ylim(-1.5,1.2); A.set_aspect("equal"); A.axis("off"); A.set_title("The tree, cut into five pieces at the dotted edges. v is the ringed node.",fontsize=12)
for a,b,c in arcs: D.add_patch(Arc(((a+b)/2,0),abs(a-b),abs(a-b)*.6,theta1=0,theta2=180,color=c,lw=2.4 if c=="black" else 1.6,ls=(0,(2,2)) if c=="black" else "-"))
for i in range(len(w)):
    dot(D,NUM[i],0,blk[i],NUM[i],i==iv)
    if leaf[i] is not None: dot(D,leaf[i],0,blk[i],leaf[i])
D.text(NUM[iv],-1.35,"v",ha="center",fontsize=15,weight="bold"); D.set_xlim(-.8,n-.2); D.set_ylim(-1.8,n*.31); D.set_aspect("equal"); D.axis("off"); D.set_title(f"Put together: from the outside in, long piece 2, left end, short piece with v, long piece 1, right end. Every edge length 1 to {n-1} once.",fontsize=12)
fig.tight_layout(); fig.savefig("figures/inner_lift.png",dpi=140); print("v on",NUM[iv],"of",n,"word",w)
