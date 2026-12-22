#!/usr/bin/env python3
"""Draws figures/ready_cone.png: one line gives every bigger hub (src/ready/WRITEUP.md, worked example), and the picture of all leaf numbers.
Usage, from the top folder: python3 src/figs/ready_cone.py"""
import sys, re, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
sys.path.insert(0, "src/ready"); from skel import Sk, member
INK, ROOT, YES, PAIR, GREY = "#1f2933", "#c2410c", "#0f766e", "#1d4ed8", "#9aa5b1"
def good(E): return sorted({q for e in E for q in e}) == list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E) == list(range(1,len(E)+1))
def off(E, D):
    F = [e for e in E if not set(e)&set(D)]; r = {q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; return [(r[a],r[b]) for a,b in F]
def line(a, E, y, D, name, title):
    assert good(E) and good(off(E,[y])) and all(good(off(E,d)) and good(off(E,list(d)+[y])) for d in D)
    top = len(E); a.plot([-.4,top+.4],[0,0],color=GREY,lw=1)
    for p,q in E:
        lo,hi = sorted((p,q)); d = hi-lo; col = YES if y in (p,q) else PAIR if any(p in t or q in t for t in D) else INK
        a.add_patch(Arc(((lo+hi)/2,0),d,d,theta1=0,theta2=180,color=col,lw=1.4 if col==INK else 2.2)); a.text((lo+hi)/2,d*.5,str(d),ha="center",va="center",fontsize=10,color=col,zorder=2.5,bbox=dict(boxstyle="round,pad=.12",fc="white",ec="none"))
    for s in range(top+1):
        c = ROOT if s==0 else YES if s==y else PAIR if any(s in t for t in D) else "white"
        a.scatter([s],[0],s=300,color=c,edgecolor=INK,lw=1.3,zorder=3); a.text(s,0,str(s),ha="center",va="center",fontsize=10,color=INK if c=="white" else "white",zorder=4)
        if s in name: a.text(s,-.62,name[s],ha="center",va="center",fontsize=11,color=INK)
    a.set_xlim(-.6,top+.6); a.set_ylim(-1,top/2+.6); a.set_aspect("equal"); a.axis("off"); a.set_title(title,fontsize=11.5,color=INK)
fig, ax = plt.subplots(1, 3, figsize=(17, 5), gridspec_kw={"width_ratios":[1,1.25,1.1]})
# v 0 with leaf 2; h 6 with leaves 1, 5; p 7 with leaf 3 and y 4
E = [(0,2),(0,6),(6,1),(6,5),(0,7),(7,3),(7,4)]
line(ax[0], E, 4, [(1,5)], {0:"v",6:"h",7:"p",4:"y"}, "h has 2 leaves. Green y comes off alone.\nThe blue pair comes off together")
F = [(2*a,2*b) for a,b in E]+[(12,1),(12,9)]; r = {q:i for i,q in enumerate(sorted({q for e in F for q in e}))}; F = [(r[a],r[b]) for a,b in F]
line(ax[1], F, r[8], [(r[2],r[10]),(r[1],r[9])], {0:"v",r[12]:"h",r[14]:"p",r[8]:"y"}, "h has 4 leaves: a copy beside each blue leaf.\ny still comes off alone. And so on: 6, 8, 10, ...")
code = "([()()])"; S = Sk(code); L = []
for l in open("src/ready/cert/s4.txt"):
    c,x = l.rstrip().split(" |")
    if re.sub(r"\d","",c) == code: L.append((c,x))
L.sort(key=lambda t: sum(map(int,re.findall(r"\d+",t[0])))); cols = plt.get_cmap("tab20").colors; own = {}; start = {}
for i,(c,x) in enumerate(L):
    S.C = {}; S.add(x)
    for C,_ in S.C.values():
        start.setdefault(i,set()).add((C[0][2],C[0][3]))
        for b in range(1,15):
            for d in range(1,15):
                if all(bool(t) for t in member(C,{2:b,3:d},None,lambda p,q:p or q)): own.setdefault((b,d),i)
a = ax[2]; assert len(own) == 14*14
for (b,d),i in own.items(): a.scatter([b],[d],s=95,color=cols[i%20],lw=0)
for i,P in start.items():
    for b,d in P: a.scatter([b],[d],s=95,facecolor="none",edgecolor=INK,lw=1.6)
a.set_xlabel("leaves on the first big node"); a.set_ylabel("leaves on the second big node"); a.set_aspect("equal"); a.set_xticks(range(1,15)); a.set_yticks(range(1,15))
for s in a.spines.values(): s.set_visible(False)
a.set_title(f"Two big nodes on p: {len(L)} lines (ringed dots, and mirrored)\ngive every pair of leaf numbers. One colour, one line",fontsize=11.5,color=INK)
fig.tight_layout(); fig.savefig("figures/ready_cone.png",dpi=150,bbox_inches="tight",facecolor="white")
