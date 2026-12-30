"""python3 src/figs/fork_refusal.py -> figures/fork_refusal.png (src/zeronode/WRITEUP.md, 'Round 2')"""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
P={'c':(0,0),'a':(2,0),'b':(4,0),'x':(6,.8),'y':(6,-.8)}; E=[('c','a'),('a','b'),('b','x'),('b','y')]
for i,h in enumerate((2,1,0,-1,-2)): P[f'p{i}']=(-2,h*.8); P[f'q{i}']=(-4,h*.8); E+=[('c',f'p{i}'),(f'p{i}',f'q{i}')]
fig,ax=plt.subplots(figsize=(9,4.6),dpi=200)
col={('a','b'):"#d9480f",('b','x'):"#d9480f",('b','y'):"#d9480f",('c','a'):"#1f5fbf"}
for a,b in E: ax.plot(*zip(P[a],P[b]),color=col.get((a,b),"#888"),lw=2.4 if (a,b) in col else 1.1)
for k,(x,y) in P.items(): ax.plot(x,y,"o",ms=8,color="#333")
for k,t in (('b','b = 0'),('a','a = 14'),('x','x = 13'),('y','y = 12'),('c','c must be 3')): ax.text(P[k][0],P[k][1]+(.75 if k=='c' else .22),t,ha="center",fontsize=10)
ax.text(1,-.35,"length 11",ha="center",color="#1f5fbf"); ax.text(3,-.35,"14",ha="center",color="#d9480f"); ax.text(-2,-2.15,"legs of 2: lengths 10 and 9 would need two leg edges that share node 1 or node 11",ha="center",fontsize=9)
ax.set_title("15 nodes: with the three longest edges placed like this, no graceful labelling exists",fontsize=10); ax.set_xlim(-4.6,7); ax.set_ylim(-2.4,2.1); ax.axis("off")
plt.tight_layout(); plt.savefig("figures/fork_refusal.png")
