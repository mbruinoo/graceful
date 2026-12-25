"""Figure for notes/proofs/surplus2_25dec.md: a caterpillar whose side O is two marked nodes ahead in one stretch, and the cut near the middle."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
w="1101011011101110111"; L=len(w); O=1; v=14                       # O = odd steps
blue,red,grey="#2b6cb0","#c05621","#888888"
cur=best=0
for i in range(2,L):
    if w[i-1]=='0': cur=max(0,cur+(1 if i%2==O else -1)); best=max(best,cur)
assert best==2 and "000" not in w
side=lambda i,leaf:(i+leaf)%2
def cnt(lo,hi,p): return sum(side(i,0)==p for i in range(lo,hi+1))+sum(w[i-1]=='1' and side(i,1)==p for i in range(lo,hi+1))
R=side(v,0); P=lambda c:c%2
def info(c): return cnt(1,c,R),cnt(c+1,L,R),cnt(c+1,L,1-c%2)-cnt(1,c,c%2)
c=max(c for c in range(1,L) if cnt(1,c,R)<=cnt(c+1,L,R)); rx,ry,miss=info(c); assert v>=c+2
print("cut after",c,"R:",rx,ry,"miss",miss)
fig,a=plt.subplots(figsize=(12.5,3.6))
for i in range(1,L): a.plot([i,i+1],[0,0],color=grey if i!=c else "white",lw=2,zorder=1)
for i in range(1,L+1):
    col=red if i%2==O else blue
    if w[i-1]=='1': a.plot([i,i],[0,.8],color=grey,lw=1.5,zorder=1); a.scatter([i],[.8],s=60,color=blue if i%2==O else red,zorder=2)
    a.scatter([i],[0],s=110,color=col if w[i-1]=='1' else "white",edgecolors=col,linewidths=2.2,zorder=3); a.text(i,-.5,str(i),ha="center",fontsize=8,color=grey)
z=[i for i in range(2,L) if w[i-1]=='0']; a.plot([z[0]-.4,z[1]+.4],[-.8]*2,color="black",lw=1.4); a.text((z[0]+z[1])/2,-1.25,"this stretch: two marked red nodes, no marked blue one",ha="center",fontsize=10)
a.plot([c+.5]*2,[-.6,1.25],color="black",ls="--",lw=1.6); a.scatter([v],[0],s=330,facecolors="none",edgecolors="black",linewidths=2,zorder=4); a.text(v,-.95,"v",ha="center",fontsize=13)
a.text(c+.5,1.35,"cut here: %d and %d nodes of v's colour on the two sides"%(rx,ry),ha="center",fontsize=11)
a.set_title("Hollow = spine node without a leaf. Red may be up to two hollow nodes ahead of blue in any stretch between the ends.",fontsize=11,loc="left",pad=14)
a.set_xlim(.3,L+.7); a.set_ylim(-1.5,1.7); a.axis("off"); fig.savefig("figures/surplus2_words.png",dpi=130,bbox_inches="tight")
