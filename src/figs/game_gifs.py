"""The building game as two GIFs. python3 src/figs/game_gifs.py
figures/explain/11_game.gif: a real play on 9 nodes, every move from a strategy that wins against every way of opening the boxes (exact search below, note = sizes of a branch's own branches).
figures/explain/11_game_count.gif: 6 nodes, note = size only; every numbering of the first three nodes loses to one of two shapes (checked below)."""
import sys,textwrap,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from functools import lru_cache
from itertools import product,permutations,combinations_with_replacement
from matplotlib.patches import Arc,FancyBboxPatch
from matplotlib.animation import FuncAnimation,PillowWriter
G,O,W,D='#5B9BD5','#F0A93B','#EEF2F5','#444'
# ---------- exact solver, note of two levels ----------
def parts(n,m=None):
    m=m or n
    if n==0: yield (); return
    for a in range(min(n,m),0,-1):
        for r in parts(n-a,a): yield (a,)+r
opens=lru_cache(None)(lambda note: sorted({tuple(sorted(c,reverse=True)) for c in product(*[[p for p in parts(s-1)] for s in note])},reverse=True)) # note = sizes of the branches; answer = the note of each branch
def places(x,k,N,L,n):
    def go(j,ys,N,L):
        if j==k: yield ys,N,L; return
        for l in range(n-1,0,-1):
            if l in L: continue
            for y in (x-l,x+l):
                if 0<=y<n and y not in N: yield from go(j+1,ys+(y,),N|{y},L|{l})
    yield from go(0,(),N,L)
@lru_cache(None)
def win(N,L,P,n):
    if not P: return True
    return any(all(answer(N,L,P,n,i,k) for k in opens(P[i][1])) for i in range(len(P)))
@lru_cache(None)
def answer(N,L,P,n,i,kids):
    rest=P[:i]+P[i+1:]
    for ys,N2,L2 in places(P[i][0],len(kids),N,L,n):
        Q=tuple(sorted(rest+tuple((y,k) for y,k in zip(ys,kids) if k)))
        if win(N2,L2,Q,n): return ys
    return None
# ---------- drawing ----------
def panel(fig): fig.clf(); return fig.add_axes([.02,.43,.96,.45]),fig.add_axes([.02,.02,.96,.40])
def arcs(q,n,num,E,new=(),bad=False):
    q.axis('off'); q.set_xlim(-.7,n-.3); q.set_ylim(-.75,(n-1)*.42+.3)
    for a,b in E:
        c=O if (a,b) in new else G; x,y=num[a],num[b]; l=abs(x-y); q.add_patch(Arc(((x+y)/2,0),l,l*.8,theta1=0,theta2=180,color=c,lw=2.8)); q.text((x+y)/2,l*.4,str(l),ha='center',va='center',fontsize=10,bbox=dict(boxstyle='round,pad=.12',fc='white',ec=c))
    used=set(num.values()); nw={num[b] for a,b in new}
    for v in range(n): q.scatter(v,0,s=360,color=O if v in nw else '#BCD6EE' if v in used else W,edgecolor='black' if v in used else '#BBB',zorder=3); q.text(v,0,str(v),ha='center',va='center',fontsize=11,color='black' if v in used else '#AAA',zorder=4)
def tree(p,P,num,E,new=(),box={},hot=None):
    p.axis('off')
    for a,b in E: p.plot(*zip(P[a],P[b]),color=O if (a,b) in new else G,lw=4,zorder=1)
    for v in P:
        if v in num or any(v in e for e in E) or v==0:
            p.scatter(*P[v],s=520,color=O if v==hot or any(v==b for a,b in new) else '#BCD6EE',edgecolor='black',zorder=3); p.text(*P[v],str(num.get(v,'?')),ha='center',va='center',fontsize=13,weight='bold',zorder=5)
    for v,t in box.items():
        x,y=P[v]; p.plot([x,x],[y,y-.62],color='#999',lw=2,ls=':',zorder=1); p.add_patch(FancyBboxPatch((x-.62,y-1.02),1.24,.42,boxstyle='round,pad=.05',fc='#F7E9C8' if v==hot else '#E4E4E4',ec='#888',zorder=2)); p.text(x,y-.81,t,ha='center',va='center',fontsize=10.5,zorder=5)
def title(fig,who,t): fig.text(.5,.955,who,ha='center',va='center',fontsize=14,weight='bold',color={'YOU':'#1F5F9E','OPPONENT':'#B86E00'}.get(who.split()[0],D)); fig.text(.5,.905,t,ha='center',va='center',fontsize=12.5)
def save(frames,name,xl,yl,size=(8,6.6)):
    fig=plt.figure(figsize=size,dpi=72)
    def draw(i):
        who,t,A=frames[i]; p,q=panel(fig); title(fig,who,t); A(p,q); p.set_xlim(*xl); p.set_ylim(*yl)
    import PIL.Image as I; ims=[]; dur=[]
    for i,(w,t,A) in enumerate(frames): draw(i); fig.canvas.draw(); ims.append(I.frombuffer('RGBA',fig.canvas.get_width_height(),bytes(fig.canvas.buffer_rgba())).convert('P',palette=I.ADAPTIVE,colors=48)); dur.append(max(2200,700+42*len(t)))
    dur[-1]+=2500; ims[0].save(name,save_all=True,append_images=ims[1:],duration=dur,loop=0,optimize=True); print(name,len(ims),'frames',sum(dur)/1000,'s')
    ims[0].convert('RGB').save('/tmp/f0.png'); sheet=I.new('RGB',(ims[0].width*3,ims[0].height*((len(ims)+2)//3)),'white')
    for i,m in enumerate(ims): sheet.paste(m.convert('RGB'),((i%3)*m.width,(i//3)*m.height))
    sheet.save('/tmp/'+name.split('/')[-1][:-4]+'_sheet.png')
# ---------- 1. a play ----------
n=9; kids={0:[1,2,3],1:[4,5],2:[6,7],3:[],4:[8],5:[],6:[],7:[],8:[]}
size=lambda v:1+sum(map(size,kids[v])); note=lambda v:tuple(sorted((size(w) for w in kids[v]),reverse=True)); say=lambda v:' + '.join(map(str,note(v)))
P={0:(4,3),1:(1.7,2),2:(4.9,2),3:(7,2),4:(.9,1),5:(2.6,1),6:(4.3,1),7:(5.6,1),8:(.9,0)}
root=next(r for r in range(n) if win(frozenset([r]),frozenset(),((r,note(0)),),n)); num={0:root}; E=[]; F=[]; pend=[0]; N,L=frozenset([root]),frozenset()
print('root number',root)
def snap(who,t,num,E,new=(),box=None,hot=None):
    num,E,new,box=dict(num),list(E),tuple(new),dict(box or {}); F.append((who,t,lambda p,q:(tree(p,P,num,E,new,box,hot),arcs(q,n,num,[e for e in E if e[1] in num],[e for e in new if e[1] in num]))))
snap('THE BUILDING GAME','Build a tree of 9 nodes. Its parts are hidden in boxes.\nThe label says how big the branches inside are, and nothing else.',num,E,box={0:say(0)})
while pend:
    X=tuple(sorted((num[v],note(v)) for v in pend))
    i=next(i for i in range(len(X)) if all(answer(N,L,X,n,i,k) for k in opens(X[i][1]))); v=next(v for v in pend if num[v]==X[i][0]); bx={w:say(w) for w in pend}
    many=len(opens(note(v)))
    if v and many>1: snap('YOU','pick a box to open: the one under node %d.'%num[v],num,E,box=bx,hot=v)
    ks=sorted(kids[v],key=note,reverse=True); K=tuple(note(w) for w in ks); assert K in opens(note(v)); new=[(v,w) for w in ks]; pend.remove(v); bx={w:say(w) for w in pend+[w for w in ks if kids[w]]}
    snap(*(('OPPONENT','opens it, and may choose any contents that fit the label.') if many>1 else ('YOU, THEN OPPONENT','You pick the box under node %d. The opponent opens it.'%num[v])),num,E+new,new,bx)
    ys=answer(N,L,X,n,i,K); num.update(zip(ks,ys)); E+=new; N=frozenset(num.values()); L=frozenset(abs(num[a]-num[b]) for a,b in E); pend+=[w for w in ks if kids[w]]
    snap('YOU','give the new nodes their numbers. No length twice, and no changes later.',num,E,new,bx)
assert sorted(num.values())==list(range(n)) and L==frozenset(range(1,n))
snap('YOU WIN','Every number from 0 to 8 and every length from 1 to 8, each used once.',num,E)
snap('WHY IT MATTERS','A plan that wins whatever the opponent does labels every tree of this size.\nWinning at every size would prove the conjecture.',num,E)
save(F,'figures/explain/11_game.gif',(-.2,8.2),(-.55,3.45))
# ---------- 2. size only: the first number already decides ----------
two=[(0,1),(0,2),(1,3),(1,4),(2,5)]; star=[(0,i) for i in range(1,6)]
ok=lambda E,r:[m for m in permutations(range(6)) if m[0]==r and len({abs(m[a]-m[b]) for a,b in E})==5]
R2=[r for r in range(6) if ok(two,r)]; RS=[r for r in range(6) if ok(star,r)]; print('top node possible at: two stars',R2,'star',RS); assert RS==[0,5] and not set(R2)&{0,5}
PS={0:(4,3),**{i:(1.2+1.4*(i-1),1.6) for i in range(1,6)}}; PT={0:(4,3),1:(2.3,2),2:(5.7,2),3:(1.5,1),4:(3.1,1),5:(5.7,1)}; F2=[]
def sn(who,t,P,num,E,new=(),box={},hot=None):
    num,E,box=dict(num),list(E),dict(box); F2.append((who,t,lambda p,q:(tree(p,P,num,E,new,box,hot),arcs(q,6,num,[e for e in E if e[0] in num and e[1] in num],[e for e in new if e[0] in num and e[1] in num]))))
bx={0:'5 nodes'}; T={0:(4,3)}
sn('WHAT IF THE LABEL IS ONLY A COUNT?','A tree of 6 nodes. You see the top node, and a box marked "5 nodes".',T,{},[],box=bx)
sn('YOU','must number the top node first. Say you choose 0.',T,{0:0},[],box=bx,hot=0)
sn('OPPONENT','opens the box: two stars. This tree can be labelled,\nbut never with 0 (or 5) on top. You are stuck.',PT,{0:0},two,two)
sn('YOU','So choose something else, say 1.',T,{0:1},[],box=bx,hot=0)
sn('OPPONENT','opens the box: one star. Now two edges have length 1.\nA star needs 0 (or 5) on top. Stuck again.',PS,dict(enumerate((1,0,2,3,4,5))),star,star[:2])
sn('YOU LOSE','0 and 5 lose to the two stars. 1, 2, 3 and 4 lose to the star.\nA count is not enough: the label must say more.',T,{},[],box=bx)
sn('THE QUESTION','How much must the label say, so that you can always win?\nIf a fixed amount is enough at every size, the conjecture is proved.',T,{},[],box={0:'?'})
save(F2,'figures/explain/11_game_count.gif',(-.2,8.2),(-.55,3.45))
