# Draft question (ON HOLD, not posted)

Held 8 Dec 2026 (agreed with the author): post nothing until an induction hypothesis survives, or a family not in
Gallian's survey is proved graceful. MathOverflow's gen-AI policy likely excludes this post; Lean Zulip or a direct
email are the venues if it is revived. If revived: put the 40-vertex failure next to the n ≤ 17 line, and state the
lemma in the forbidden-pattern form that `lean/TwoLeaf.lean` checks (the word form is proved on paper only).

**Title:** Building graceful trees by inserting two leaves at a time — has this been studied?

**Tags:** co.combinatorics, graph-theory, trees, reference-request

---

Let $T$ be a tree with $m$ edges and a graceful labelling (labels $0,\dots,m$, edge differences $1,\dots,m$). Insert
two new labels at gaps $g_1\le g_2$, so each old label $z$ becomes $z+[z\ge g_1]+[z\ge g_2]$, and attach a new leaf
at each new label. Each old difference $d$ grows by $c_d\in\{0,1,2\}$.

**Lemma.** The new differences are distinct iff $c_1c_2\cdots c_m \in 0^a(1\mid 20)^*2^b$; the two missing
differences are then $a+1$ and $m-b+2$.

Inserting one label this way is known (Dagal–Hugo, arXiv:2105.01514), but some trees have no graceful labelling
reachable from a single edge by one-leaf insertions (the smallest has 12 vertices). With two-leaf insertions, every
tree on at most 17 vertices is reachable.

> Is this lemma, or building graceful trees by two-leaf insertions, in the literature?

Lean proof and code: **[link]**. (Found with AI assistance.)

---

Held back for comments: two-leaf insertions alone fail for the spider with legs 6, 13, 20; MathWorld's page credits
the one-leaf step to E. Pegg Jr.; not found in Gallian's survey (2026 edition), Edwards–Howard, Superdock.
