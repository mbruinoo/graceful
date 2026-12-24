# figures/catpos_lemma2.png : a cut near the balance point that cannot be used, and the neighbouring one that can (LEMMA2.md, v on E, K1 with one bare node).
import os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
w=[1]*22; w[8]=0; w[13]=0; w[16]=0; L=len(w); s=20  # step 21, spine node
C=["#1f6fb4","#d9822b"]
def cnt(c):
    n=[[0,0],[0,0]]
    for i in range(L):
        n[i>=c][i%2]+=1
        if w[i]: n[i>=c][1-i%2]+=1
    return n
fig,ax=plt.subplots(2,1,figsize=(12,5.6))
for a,c,bad in ((ax[0],9,True),(ax[1],8,False)):
    n=cnt(c)
    for i in range(L-1): a.plot([i,i+1],[0,0],color="#777",lw=1.6,zorder=1,ls=":" if i==c-1 else "-")
    for i in range(L):
        if w[i]: a.plot([i,i],[0,.8],color="#777",lw=1.6,zorder=1); a.scatter(i,.8,s=70,color=C[1-i%2],zorder=3)
        a.scatter(i,0,s=120,color=C[i%2],zorder=3,edgecolor="black" if not w[i] else "none",linewidth=2.2)
    a.annotate("v",(s,-.12),(s,-.62),ha="center",fontsize=13)
    a.plot([c-.5]*2,[-.9,1.25],color="#c0392b" if bad else "#2e8b57",lw=2.5)
    a.text(c-.7,1.4,f"left piece: {n[0][0]} blue, {n[0][1]} orange",ha="right",fontsize=11); a.text(c-.3,1.4,f"right piece: {n[1][0]} blue, {n[1][1]} orange",ha="left",fontsize=11)
    a.set_title("This cut cannot be used: the only ringed node of the left piece stands right at the cut" if bad else "One step to the left it works: the left piece now has a leaf at the cut",fontsize=12,loc="left")
    a.set_xlim(-.8,L-.2); a.set_ylim(-1,1.8); a.axis("off")
fig.text(.01,.01,"Blue and orange: the two sides of the tree. Black ring: a node of the inner path with exactly two neighbours (its two ends aside). v: the node that must take a chosen place.",fontsize=10.5)
plt.tight_layout(rect=(0,.04,1,1)); plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../figures/catpos_lemma2.png"),dpi=130); print(cnt(9),cnt(8))
