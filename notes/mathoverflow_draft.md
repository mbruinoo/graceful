# Draft MathOverflow question (not posted)

**Title:** Is this two-leaf insertion rule for graceful trees known?

**Tags:** co.combinatorics, graph-theory, trees, reference-request

---

Take a graceful labelling of a tree with $m$ edges (labels $0,\dots,m$, edge differences $1,\dots,m$). Insert two new
labels: choose gaps $g_1\le g_2$, raise each old label $z$ by $[z\ge g_1]+[z\ge g_2]$, and attach one new leaf at each
of the two new labels. Each old edge difference $d$ grows by $c_d\in\{0,1,2\}$, the number of new labels strictly
inside the edge.

**Lemma.** The new differences $d+c_d$ are pairwise distinct iff the word $c_1c_2\cdots c_m$ has the form
$0^a\,(1\mid 20)^*\,2^b$. Then the unused differences are exactly $a+1$ and $m-b+2$, so the result is graceful iff the
two new edges have those two differences.

(Lean 4 proof: **[link]**. The one-label analogue, word $0^a1^b$, is the insertion step in Dagal–Hugo,
arXiv:2105.01514, and on MathWorld's Graceful Tree Conjecture page.)

By computer search, every tree on at most 17 vertices has a graceful labelling obtained from a single edge by such
two-leaf insertions, including the 1,514 trees on 12–17 vertices for which no labelling can be built by one-leaf
insertions. Two-leaf insertions alone do not always suffice: the spider with legs 6, 13, 20 has no such labelling.

**Question.** Is this lemma, or the idea of building graceful trees by inserting two leaves at a time, in the
literature? I did not find it in Gallian's survey.

Code and details: **[repository link]**. (Found with the help of an AI system; the lemma is machine-checked.)
