"""Leaves to set aside against tree size, mod k and exact. Numbers from src/reserve_mod_k/tables/scan.txt and notes/reserve_scan_27dec.md, as in notes/reserve_mod_k_30dec.md."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
n=[60,120,250,500,1000,2000,4000]
D={11:[8,8,6,8,8,8,8],31:[14]*7,63:[None]+[21]*6,101:[None]+[28]*6,151:[None,None,43,37,37,37,37]}
C=dict(zip(D,["#86b6ef","#5598e7","#2a78d6","#1c5cab","#0d366b"]))
f,ax=plt.subplots(figsize=(9.5,6)); f.set_facecolor("#fcfcfb"); ax.set_facecolor("#fcfcfb")
for k,y in D.items():
    p=[(a,b) for a,b in zip(n,y) if b]; ax.plot(*zip(*p),color=C[k],lw=2.2,marker="o",ms=7)
    ax.text(4400,p[-1][1],f"mod {k}",va="center",fontsize=12,color="#0b0b0b")
ex=[(250,32),(500,50),(1000,87)]
ax.plot(*zip(*ex),color="#eb6834",lw=2.2,marker="s",ms=8); ax.text(1080,87,"exact graceful numbering\n(easier test: 1 try in 10)",va="center",fontsize=12,color="#0b0b0b")
ax.set_xscale("log"); ax.set_xticks(n,[f"{x:,}" for x in n]); ax.minorticks_off(); ax.set_xlim(52,7200); ax.set_ylim(0,97)
ax.set_xlabel("nodes in the tree",fontsize=12); ax.set_ylabel("leaves set aside so that half the trees finish",fontsize=12)
ax.set_title("Mod k, the number of spare leaves stops depending on the tree's size",loc="left",fontsize=14,pad=14)
ax.grid(axis="y",color="#e1e0d9",lw=.8); ax.set_axisbelow(True)
for s in ("top","right","left"): ax.spines[s].set_visible(False)
f.text(.01,.01,"Random trees, 20 per point, one program. Large k is limited by the program, so it is not drawn.",fontsize=10,color="#52514e")
f.tight_layout(rect=(0,.03,1,1)); f.savefig("figures/reserve_mod_k.png",dpi=140)
