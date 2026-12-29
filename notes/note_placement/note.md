# α-labellings of subcubic lobsters

*[Author line: left open, for the author to write.]*

*[Statement of how this note was made: left open, for the author to write.]*

*Draft, 27 December 2026.*

## Abstract

We show that every subcubic lobster (maximum degree at most 3) with at least 3 vertices has an α-labelling, except five small trees and one infinite family, none of which has one. Hence Questions 7.2 and 7.3 of Luiz's thesis have the answer yes at every size, and the conjecture of Brankovic, Murch, Pond and Rosa, that trees of maximum degree 3 with a perfect matching have an α-labelling, holds for lobsters. We then ask where chosen vertices can sit. In a caterpillar of maximum degree 3 without three consecutive inner spine vertices of degree 2, every vertex takes every position in its colour class, apart from one parity exception, if there are at least 14,000 vertices, or at least 16 and a balance condition holds. For lobsters we place both spine ends at once, and we join such trees to arbitrary graceful trees. Most proofs are computer-assisted.

## 1. Introduction

The Graceful Tree Conjecture of Ringel, Kotzig and Rosa says that every tree has a graceful labelling. An α-labelling (Rosa 1967) is a stronger kind, and not every tree has one. Which trees of maximum degree 3 have an α-labelling is open in general. We settle it for lobsters.

**Every lobster with at least 3 vertices and maximum degree at most 3 has an α-labelling, except five trees with 8, 9, 10, 10 and 12 vertices and one infinite family with 7, 15, 23, … vertices, and none of these has one** (Theorem 1). Two consequences:

* **Questions 7.2 and 7.3 of A. G. Luiz's doctoral thesis (2018) have the answer yes at every size** (Corollary 1.1). They ask for α-labellings of the lobsters of maximum degree 3 on at least 15 vertices that the thesis leaves open.
* **Every lobster of maximum degree at most 3 with a perfect matching has an α-labelling** (Corollary 1.2). This is the conjecture of Brankovic, Murch, Pond and Rosa (Conjecture 4.2 of the thesis) for lobsters.

To our knowledge, these two answers have not appeared before for every size.

The second half of the note is about *where* vertices can sit. Two trees can be joined by an edge, keeping an α-labelling, when the two ends of the new edge sit at matching places (Kotzig 1973); a *place* is the position of a vertex within its colour class. The joining is then only as useful as the knowledge of which places a chosen vertex can take. We record such knowledge for caterpillars (Theorems 2 and 3) and for the two spine ends of a lobster (Theorems 4 and 5), and join these trees to graceful trees (Theorem 6).

All terms are defined in §2. Throughout, a spine vertex is *bare* if nothing hangs at it.

### 1.1 Main results

**Theorem 1 (which lobsters; Proved, computer-assisted).** Every lobster with at least 3 vertices and maximum degree at most 3 has an α-labelling, except five trees with 8, 9, 10, 10 and 12 vertices and one infinite family with 7, 15, 23, … vertices. None of the exceptions has one.

**Corollary 1.1 (Luiz's Questions 7.2 and 7.3; Proved).** Let G be a lobster of maximum degree 3 with at least 15 vertices. If G has no Y-leg and two forbidden endings and is not in the thesis's family ℱ (Question 7.2), or if G has a Y-leg (Question 7.3), then G has an α-labelling. (The three terms are recalled in §3.)

**Corollary 1.2 (perfect matchings; Proved).** Every lobster of maximum degree at most 3 with a perfect matching has an α-labelling.

**Theorem 2 (caterpillars, one class up to two ahead; Proved, computer-assisted).** Let T be a caterpillar with n ≥ 16 vertices and maximum degree at most 3. On the path of all non-leaf vertices, call a vertex *marked* if it has degree 2 in T and is not an end of that path. Suppose no three marked vertices are consecutive, and the two colour classes can be named E and O so that on every subpath the marked vertices in O exceed those in E by at most 2. Then for every vertex v and every place t of the class of v there is an α-labelling of T with v on place t, with one exception: if v is the only vertex of T of degree 2, then v takes exactly the places 0, 2, 4, … of its class.

**Theorem 3 (large caterpillars; Proved, computer-assisted).** The same conclusion, with the same exception, holds for every caterpillar with **n ≥ 14,000** vertices, maximum degree at most 3 and no three consecutive marked vertices, with no condition on the classes.

In particular every vertex v of these trees can receive the label 0 in a graceful labelling. That the exceptional vertex takes no odd place is Classical (Anick 2016, Theorem 3).

**Theorem 4 (lobsters, both spine ends; Proved, computer-assisted).** Let a lobster of maximum degree at most 3 with n vertices be given by a spine word over 0, 1, 2, 3 (§2.5) with no 000. Let p, q be places for the first and last spine vertex, distinct if the two are in the same class, with min(p, q) ≤ 4, and if min(p, q) = 0 then max(p, q) ≥ 5. If n ≥ 22, some α-labelling puts the ends on p and q, unless the parity obstruction of §2.4 excludes the pair, or the tree is one of two explicit lobsters (with 22 and 25 vertices) with particular places. For words over 0, 1, 2 the statement holds from n ≥ 19 with no other exception.

**Theorem 5 (both ends far from the extremes; Proved, computer-assisted).** For a lobster over 0, 1, 2 whose spine word contains none of 111111, 202020, 020202, any two places of the spine ends that are each at least 23 from the lowest and the highest place of their class (17 if both ends are in one class, the places then distinct) are realised by an α-labelling.

**Theorem 6 (joining; Proved, resting on Theorems 2 and 3).** Let A be a caterpillar of the kind in Theorem 2 (n ≥ 16) or Theorem 3 (n ≥ 14,000), x a vertex of A other than its only vertex of degree 2 (if there is exactly one), and s the size of the class of x. Join x by a new edge to any vertex y of any graceful tree B with |B| ≤ 2s. The new tree is graceful. If B has an α-labelling and the class of y has at most s vertices, the new tree has an α-labelling.

### 1.2 Method and credit

The method of Theorem 1, four-letter spine words, a ring lemma and a finite table of labelled blocks, is that of Younso's preprint, which shows the weaker statement *graceful* for the same trees; added here are that an α-labelling survives the ring step, the exceptions, that they have no α-labelling, and a new table. The corollaries are Theorem 1 read against the definitions of Luiz's thesis.

The joining rule is Classical (Kotzig 1973, Lemma 5; with a second tree that is only graceful, Chen, Lu and Yeh 1997, Theorem 1). Every induction for Theorems 2 to 5 uses it: cut the spine, label the pieces, stack the labellings. A second tool, a "block" removed from both ends of the spine, is used for lobsters. The parity count modulo 2 is Theorem 1.1 of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012 (Classical); we use it with forced positions, and Theorem 1 uses the exact form.

The linear diagram (§2.2) is in print: Alemany-Puig, Esteban and Ferrer-i-Cancho draw a graceful caterpillar with its vertices at consecutive integers of a line and its edges as semicircles, and read each label as a length ([arXiv:2312.04487](https://arxiv.org/abs/2312.04487), 2023, Figure 1.1(c)); Li draws a graceful tree with arcs marked by their lengths ([arXiv:2610.34877](https://arxiv.org/abs/2610.34877), 2026). That the edges of an α-labelling, taken as intervals of the line, share a unit interval was observed by Frucht (1992–93; reported in Gallian's survey). One position for each length is Sheppard's labelling sequence (1976).

### 1.3 Related work

*Lobsters of maximum degree 3.* Luiz, Campos and Richter (report 2017, Theorem 3; Luiz's thesis 2018, Theorem 4.4) give α-labellings when no vertex carries two leaves off the spine and there is at most one forbidden ending, and settle the perfect-matching case when the contree is balanced (report, Corollary 6; thesis, Corollary 4.7; see also their article of 2019). For 15 to 36 vertices Questions 7.2 and 7.3 were answered by computer (Brinkmann et al. 2012, as reported on p. 91 of the thesis), and the same search decides the perfect-matching conjecture to that size. Brinkmann et al. also ask (their Question 6.2.1) whether, from some size on, the trees of maximum degree 3 without an α-labelling are exactly those with their parity property; Theorem 1 answers this for lobsters (Corollary 1.3). That lobsters of the kind in Theorems 4 and 5 are graceful is known in several cases: Morgan 2005 (perfect matching), Krop 2014 (almost perfect matching). Younso (November 2026, preprint) shows graceful for all lobsters of maximum degree 3. A [December 2026 repository](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/graph-theory/bermond-degree-four/PROOF.md) claims graceful for lobsters of maximum degree 4 (not peer reviewed). A second preprint of Younso ([hexagon 2612.01789](https://hexagonmath.org/2612.01789v4), December 2026, not peer reviewed) claims that every tree above some unstated size is graceful; if right, it contains the graceful, but not the α or the placement, part of our statements for large trees.

*Paths.* Depth sets of path vertices: Kotzig 1973 (end vertex) and Cattell 2007 (every vertex, with the corrections noted in an earlier note of ours).

*Caterpillars.* Rosa 1967 labels every caterpillar, with a spine end on place 0. Chung and Hwang 1981 prove that in a caterpillar whose spine vertices all carry the same number of leaves (the ends one more) every vertex can get 0 in a graceful labelling; this contains one tree of our class for each even number of vertices. Luiz, Campos and Richter 2020 (Theorem 16) show that every vertex can get 0 for caterpillars with a perfect matching, and state as their Conjecture 2: "All caterpillars with diameter at least five are 0-rotatable." Theorems 2 and 3 settle it, in α form, for the trees they cover. The name *universal α-graceful* for "every vertex gets 0 or the largest label in some α-labelling" is from Makadia, Karavadiya and Kaneria 2019 (*Proyecciones*).

*Joining.* Huang, Kotzig and Rosa 1982 glue at vertices labelled 0. Barrientos and Minion 2019 build chains of α-trees glued at vertices on 0 and on the gap. Lapierre and McGuinness 2015 attach rooted trees at every vertex of an inner tree. Broersma and Hoede 1999 double a tree across a perfect matching; Luiz, Campos and Richter 2017, Theorem 14 (Luiz 2018, Theorem 4.13), show that this keeps α. In none of these can the joined vertex be chosen. Nearest to Theorem 6: Shan and Zhong ([arXiv:2605.14295](https://arxiv.org/abs/2605.14295), Theorem 2) join a path by its end to any vertex, with a bound of the same kind.

### 1.4 Status words

*Proved* means: a complete argument is written in the file cited, and it passed the project's two-reader route (one reader attacked the argument, a second wrote the clean version with its own check; for results before 23 December 2026, two readers found no gap). The readers and referees are separate sessions of an AI model, not people. *Classical* means due to others, cited. *Conjecture* means believed, not proved. *Observation* means found by computer within the stated bound. *Fails* means a counterexample is recorded. "Computer-assisted" means that part of the proof is a finite computation (§8). "Machine-checked" means checked in Lean 4; the theorems of §3 to §6 are not in Lean, apart from what is marked so.

## 2. Definitions

### 2.1 Labellings and places

A tree T on n vertices has a unique bipartition into colour classes A and B, of sizes a and b. A *graceful labelling* is a bijection φ from V(T) to {0, …, n−1} whose edge labels |φ(u) − φ(w)| are 1, …, n−1. It is an *α-labelling* if some λ separates the ends of every edge: one end has label at most λ, the other more. Then one colour class takes the labels up to λ; call it *low*.

The **place** of a vertex v is φ(v) if v is in the low class, and n−1−φ(v) if not. So places are a bijection p from A onto {0, …, a−1} and from B onto {0, …, b−1}, and the edge uw has label n−1−p(u)−p(w). Hence an α-labelling is the same as such a pair of bijections in which the sums p(u)+p(w) over the edges are 0, 1, …, n−2, once each. We say "v takes place t". The *depth* of v is (size of its class) − 1 − p(v).

*Reversal* (Classical; machine-checked). Replacing every place by the depth turns a sum s into n−2−s. So the set of places a vertex takes is symmetric about the middle of its class, and places 0 and top are exchanged.

A place 0 is the label 0 or n−1 in a graceful labelling, so "v takes place 0" gives a graceful labelling with v on 0.

### 2.2 The linear diagram

Put the vertices on the number line at their labels and draw each edge as an arc above the line.[^diagram] The **length** of an edge is the distance between its two ends, which is its label. A labelling is graceful when the lengths are 1, …, n−1, once each. It is an α-labelling when one gap between consecutive vertices lies under every arc: the vertices to the left of the gap are the low class. The place of a vertex is then its distance from its own end of the line, counted in vertices of its class.

![a lobster with a perfect matching, and its linear diagram with one gap under every arc](../../figures/luiz_perfect_matching.png)

*Middle: the linear diagram of the tree on the left. Every arc is above the gap between vertices 4 and 5 (the figures say "node" for vertex).*

### 2.3 The joining rule

**Lemma 1 (Classical: Kotzig 1973, Lemma 5; Chen, Lu, Yeh 1997, Theorem 1 for part (b)).** Let X and Y be disjoint trees, x in X, y in Y, and T = X ∪ Y + xy. Let X have an α-labelling in which x has depth d and place t.

(a) If Y has an α-labelling in which y has place d, then T has an α-labelling in which x has place t.

(b) If Y has a graceful labelling in which y has label d, then T has a graceful labelling in which x has label t.

*Proof of (a).* Keep the places of X and raise the places of Y by the number of vertices of X in the same class of T. The sums inside X are 0, …, |X|−2; those inside Y become |X|, …, n−2; the new edge has sum |X|−1. *Proof of (b).* Raise the labels of the class of X not containing x (the low class being x's) by |Y|, and label Y by f + (|Y|−1−γ), where γ is the given labelling and f the size of x's class. The edges of Y keep the labels 1, …, |Y|−1, those of X get |Y|+1, …, n−1, and the new edge gets |Y|. ∎

In the linear diagram, (a) reads: cut X at its gap, move the two halves |Y| apart and put the diagram of Y between them. Every arc of X grows by |Y|, the arcs of Y keep their lengths, and the new edge gets the length |Y|. In (b) the same is done with a graceful diagram of Y, which needs no gap.

![a path of 4 vertices and a star, joined by inserting the second diagram into the gap of the first](../../figures/tuck_alpha.png)

*Lemma 1 (b) on a path and a star (the figure says "node" for vertex, "tucked" for inserted).*

So in (a), X is placed "outside" and Y "inside". For k pieces the same rule applied repeatedly gives a stacking lemma: one gives the k−1 new edges different levels and checks one equation for each (proof file for Theorem 3, §2). Lemma 1, (a) and (b), is machine-checked (Lean); the stacking lemma is not.

**Proposition 2 (hanging a tree at a full root; Proved, machine-checked).** Call (X, v) *full* if v takes every place of its class, and let f be that class size. If (X, v) is full, a rooted tree (C, c) has all of 0, …, f−1 among the places of c, and C has at most f vertices at odd distance from c, then X with C hung at v by the edge vc is again full at v. (Lemma 1 and reversal; [earlier note](../note_root_positions/note.md), Theorem J.)

### 2.4 The parity obstruction

**Lemma 3 (balance).** In every α-labelling, Σ_v (deg v − 1) · p(v) = (a−1)(b−1).

*Proof.* Summing all edge sums counts p(v) deg(v) times, and gives (n−1)(n−2)/2. Subtract Σ_v p(v) = a(a−1)/2 + b(b−1)/2; with n = a+b the difference is (a−1)(b−1). ∎

Modulo 2 only the vertices of even degree remain; in a tree of maximum degree 3 these are the vertices of degree 2. Modulo 2 the statement is Theorem 1.1 of Brinkmann et al. (Classical). Shiue and Lu 2012 use the same two-way count for the shortest edges.

**Forced places.** If a spine end is a leaf on place 0, then its neighbour is on place 0 of the other class, because the edge with sum 0 joins the two places 0; if that neighbour has degree 2, its other neighbour is on place 1, because of the sum 1. The same holds from the top. Call a vertex *known* if its place is requested or forced in this way. On a class, the sum of the places of the degree-2 vertices is known modulo 2 if all of them are known, or if all vertices of odd degree in the class are known (the sum of all places is fixed). A request (places for some vertices) is **excluded** by the parity obstruction if this sum is known on both classes and the total is not (a−1)(b−1) modulo 2. An excluded request cannot be met. Each proof file states the list of forced vertices for its setting.

### 2.5 Caterpillars, lobsters, words

A *caterpillar* is a tree whose non-leaf vertices form a path. Its **spine** here is that path, possibly extended by an end leaf. A caterpillar of maximum degree 3 is a word over {0, 1}: letter 1 is a spine vertex with one leaf, letter 0 one without. A spine vertex with exactly two neighbours is then an inner letter 0, or an end letter 1.

A *lobster* is a tree that becomes a caterpillar when its leaves are deleted. In §5 a lobster of maximum degree 3 is written as a word over {0, 1, 2, 3} along a chosen spine x₁ … x_L: letter 0 means x_i carries nothing, 1 a leaf, 2 a pendant path of 2 vertices, 3 a vertex with two leaves. The "spine ends" are x₁ and x_L (a leaf of the tree if the letter is 0). §3 uses a different, longer spine.

## 3. Which subcubic lobsters have an α-labelling

In this section the spine is a **longest path** x₀ … x_{m+1}. Its two ends are leaves, and the inner vertex x_i carries nothing (letter 0), a leaf (L), a path of 2 vertices (P), or a vertex with two leaves (C). Every lobster with at least 3 vertices and maximum degree 3 is such a word.

**Theorem 1 (Proved, computer-assisted; [proof](../proofs/subcubic_lobster_alpha_26dec.md)).** Every lobster with at least 3 vertices and maximum degree at most 3 has an α-labelling, except the five trees 0PL, 0CL, LCL, 00CL, 0PCL (8, 9, 10, 10 and 12 vertices) and the family (0P)^k 0 with k odd (7, 15, 23, … vertices). None of these has one.

![the five trees and the first members of the family](../../figures/subcubic_alpha_exceptions.png)

**Corollary 1.3 (Proved).** Among lobsters of maximum degree at most 3 with at least 15 vertices, those without an α-labelling are exactly those with the parity property of Brinkmann et al. So their Question 6.2.1 has the answer yes for lobsters (in our words; we have the question through Luiz's thesis, p. 92). For all trees of maximum degree 3 the question stays open.

*Idea, using the ring step of Younso, who showed these lobsters graceful.* Read the word letter by letter. A *ring step* joins a labelled block to what has been built, keeping an α-labelling: in the linear diagram the tree built so far is moved to the middle, the new block is placed around it, on both sides of the gap, and one arc joins the two; a finite table of labelled blocks, closed under the letters, then serves every word but a finite list and the family. The exceptions are shown to have none by hand: the family by Lemma 3 (the number of vertices forces a parity contradiction), the five trees by a case analysis of the edge sums. *By computer only:* the closure of a finite graph (19,619 states) and the 1,044 stored labellings. The labellings are stored one per line, so each can be tested by hand. A referee also searched every tree of maximum degree 3 with 3 to 20 vertices completely (96,838 trees) and found no other exception among the lobsters.

![one ring step in the linear diagram](../../figures/subcubic_ring_step.png)

*One ring step: the old diagram (grey) sits in the middle, the block (green) around it, and the red arc joins them (the figures say "node" for vertex).*

### 3.1 Luiz's two questions and the perfect matchings

Luiz's thesis takes a longest path as spine and removes its edges; the pieces that still have an edge are the *legs*. A leg is a path of 2 vertices (the letter L), a path of 3 vertices (P), or a vertex with three neighbours, a **Y-leg** (C). A **forbidden ending** at one end of the spine is a word beginning 0P, LP or LLP; at the other end, the mirror images P0, PL, PLL. The family **ℱ** consists of the trees made from a tree on 4k vertices, all of odd degree, by placing one new vertex on every edge. Question 7.2 (thesis, p. 161) asks for α-labellings of the lobsters of maximum degree 3 on at least 15 vertices with no Y-leg and two forbidden endings, not in ℱ; Question 7.3 asks the same for those with a Y-leg.

*Proof of Corollary 1.1.* First, the lobsters of maximum degree 3 in ℱ are exactly the words (0P)^i 0 with i odd. In such a lobster the new vertices have degree 2, the old ones degree 1 or 3, and the two kinds alternate along every edge. The spine starts and ends at leaves, which are old, so its vertices are alternately old and new. A new spine vertex has letter 0. An old inner spine vertex has degree 3, so it has a new neighbour off the spine, whose other neighbour is a leaf because the tree is a lobster: letter P. So the word is (0P)^i 0; the old vertices number 2i + 2 = 4k, so i is odd. The converse is direct. Now G has at least 15 vertices, so it is not one of the five trees of Theorem 1. It is not in the family either: in Question 7.2 by hypothesis, and in Question 7.3 because no member of ℱ has a Y-leg. So Theorem 1 applies. ∎

ℱ has to be left out of Question 7.2, since its members have two forbidden endings and no α-labelling. The bound 15 is not sharp: the answer to Question 7.3 is yes from 13 vertices on, and that to Question 7.2 from 10 on, if "without Y-legs" means for some spine (if it means for every spine, at every size). Details: [proof](../proofs/luiz_questions_27dec.md), [referee](../../tools/meet/referee/luiz_questions_onB.md).

*Proof of Corollary 1.2.* Two leaves at one vertex cannot both be matched. Each of the five trees of Theorem 1 has a vertex with two leaves (in 0PL it is seen in the reading 0C0), and a word (0P)^k 0 has 4k + 3 vertices, an odd number. So no exception of Theorem 1 has a perfect matching. ∎

The cases of a balanced contree (Corollary 6 of the 2017 report; Corollary 4.7 of the thesis) and of at most one forbidden ending (Theorem 3; Theorem 4.4) are Luiz, Campos and Richter's; the case added here is that of two forbidden endings and an unbalanced contree, the smallest being 0PP0. Details: [proof](../proofs/luiz_questions_27dec.md) §5, [referee](../../tools/meet/referee/luiz_questions_onB.md) §3.

## 4. Caterpillars

**Theorem 2** is as stated in §1.1. **Proved**, computer-assisted ([proof](../proofs/surplus2_25dec.md)). Corollary (Proved): every vertex of such a tree can get the label 0, and two such trees joined at any two vertices form a tree with an α-labelling.

![a caterpillar with one class two ahead, and a cut](../../figures/surplus2_words.png)

*A tree of the class, with a cut used in the proof (the figures say "node" for vertex).*

*Idea.* The induction carries more than the statement: it asks for a place of v and a "wish" at each spine end (a parity, and not on the five lowest or five highest places). The word is cut near the point where the two parts hold equally many vertices of v's class, and the two halves are stacked by Lemma 1 (in the linear diagram one half goes into the gap of the other, so its arcs are the short ones); the wishes make the joining edge have the right sum. Some cuts near balance fail for reasons tied to the wishes; the proof lists them and shows that another cut always remains.

*By hand* from 98 vertices on. *By computer:* every size from 16 to 97, by two sets of programs that share no code; at 31 vertices also by search alone (352,180,592 demands, 0 open).

Earlier theorems of this line, all **Proved** with computer-checked bases, are now special cases (apart from the size 15 in the second):
* words with no 000 and no 1111 in which, on every stretch of the spine, the numbers of bare vertices in the two classes differ by at most 2, n ≥ 16 ([proof](../proofs/catpos_23dec.md));
* all marked vertices in one class, n ≥ 15 ([proof](../proofs/sameside_24dec.md));
* the same with "at most 1 ahead" in place of 2, n ≥ 16 ([proof](../proofs/wide_24dec.md)).

**Theorem 3** is as stated in §1.1. **Proved**, computer-assisted ([proof](../proofs/inner_25dec.md)).

*Idea.* No induction on v. Cut the word into a short piece containing v, whose places come from a finite table, the two ends, and at most two long pieces, and stack them in one of eleven orders so that v is lifted to the place asked. That the sizes always fit is a system of linear inequalities, settled by certificates checked in exact arithmetic. Trees in the class of Theorem 2 are taken from there.

![a tree in five pieces, stacked](../../figures/inner_lift.png)

*The method on a small tree: the pieces are stacked so that the long pieces lift v to its place. The theorem needs 14,000 vertices; the picture only shows the stacking.*

Theorem 3 rests on Theorem 2 and on Theorems A and B below. The same proof gives 12,500 vertices; we state the number that was refereed as a whole. **Observation** (all caterpillars of maximum degree at most 3 with 16 to 31 vertices, runs of bare vertices of any length allowed; two programs, [report](../../tools/meet/referee/allcat_A.md)): the only places missed, the exception aside, are the middle places of the two ends of a path on 4k+1 vertices (Classical, Cattell 2007). Whether Theorem 3 holds below 14,000 vertices is a **Conjecture** from 16 vertices on (trees of Theorem 2 aside). The printed layouts of the proof do miss some requests below about 3,000 vertices.

### 4.1 The two ends of the spine, with no condition on the classes

Theorems A and B are **Proved**, computer-assisted, for words with no 000.

**Theorem A ([proof](../proofs/aprime26_25dec.md)).** Let n ≥ 27, G the size of the class of the last spine vertex, p ∈ {0, 1}, and ⌊26n/100⌋ − 3 ≤ q ≤ G − 1. Then some α-labelling has the first spine vertex on place p and the last on place q, unless the parity obstruction excludes it. For 17 to 38 vertices the same holds for every q ≥ 4. (q ≥ 3 **Fails**: seven trees, the smallest with 17 vertices.)

**Theorem B ([proof](../proofs/aprime_24dec.md), §8).** For n ≥ 18 the last spine vertex takes every place of its class, the first left free. The one exception is the word 0 1^k (bare first vertex, all others with a leaf), where it takes exactly the even places.

*Idea.* Cut where the number of vertices in the last vertex's class reaches q; the request then reproduces itself in the two pieces. *By hand* from 85 vertices for A and from 95 for B. *By computer:* for A the base 17 to 84 vertices by three programs sharing no code, and a lemma on short end pieces of 28 to 35 vertices (13,305,134 demands) likewise; for B the base 18 to 94 vertices by two programs. The earlier version of A with ⌊8n/25⌋ − 3 (n ≥ 28) is also **Proved** ([proof](../proofs/aprime_24dec.md)). With 0.24 in place of 0.26 the statement is a **Conjecture** (hand part and short-piece lemma go through by program; the base was not run).

![the places now promised](../../figures/slope26.png)

*Grey: the places promised with 8/25. Blue: with 26/100.*

## 5. Lobsters: the two spine ends

Throughout this section spine words contain no 000.

### 5.1 One end near an extreme

**Theorem 4, words over 0, 1, 2 (Proved, computer-assisted; [proof](../proofs/lobster_anyletters_26dec.md)).** n ≥ 19. Let p, q be places for x₁ and x_L (distinct if in the same class), with min(p, q) ≤ 4, and if min(p, q) = 0 then max(p, q) ≥ 5. Some α-labelling realises them unless the parity obstruction excludes the pair; an excluded pair is impossible. The same holds if p and q are both counted from the top of their classes. Below 19 vertices this fails: at 18 vertices the word 002001222 with places (0, 6) is impossible and not excluded.

![one step of the induction and the promised pairs](../../figures/lobster_anyletters.png)

**Theorem 4, words over 0, 1, 2, 3 (Proved, computer-assisted; [proof](../proofs/lobster_deg3_27dec.md)).** n ≥ 22, same hypotheses on p and q. Some α-labelling does it, unless the pair is excluded or the tree is 3131313 (22 vertices) with places {2, 4} or {3, 5}, or 313101313 (25 vertices) with places {2, 3}. These exceptions are impossible. The same with places counted from the top.

![what a spine vertex may carry, and one step](../../figures/lobster_deg3.png)

*Idea.* Induction on n. Remove a block at both ends of the spine which carries the longest edges, or cut a short piece from one end and join by Lemma 1; what is left is a shorter lobster of the same kind, asked for a pair of the same kind. In the linear diagram the block carries the longest arcs, around the outside, and the shorter lobster sits inside (middle picture above). *By hand:* the count modulo 2 and the words it can touch, the two tools, and the step from a word to a shorter one. *By computer:* finitely many readings of letters, and the base. For letters 0, 1, 2 the step for n ≥ 38 treats 276 cases of places and 1,096,214 branches with none open; the base 19 to 25 vertices runs over 83,466,258 pairs (1,424 excluded, none open). With the letter 3, the step for n ≥ 54 reads 286 pairs of places with 215,348,272 readings and none open, and the base covers 22 to 53 vertices.

**Corollary (Proved).** Cut a word of the second kind into two pieces of at least 22 vertices each, each with a letter from {0, 2} and one from {1, 3} among its *inner letters*, here those with at least three letters of the piece before them and at least three after. Let A be the number of vertices of the first piece in the class of x₁, and g the number of its vertices in the class of x_L. Then every pair with p ≤ A − 2 and q ≥ g + 1 is realised, with no condition near the extremes and nothing excluded. (Proof file, §10; that 22 vertices suffice was shown by its referee.)

### 5.2 Long tails

**Theorem (Proved, computer-assisted; [proof](../proofs/lobster_tails_26dec.md)).** Let the spine word have at most 3 letters of any kind, then at least 4 letters alternating 2 and 0 (starting with either), then at most 3 letters of any kind, with n ≥ 19 vertices. Let one of p, q be at most 2 from an end of its class, and p, q not both below 4 and not both within 4 of the top. Then some α-labelling realises them unless the parity obstruction excludes the pair; an excluded pair is impossible.

This is not contained in Theorem 4: for tails it promises in addition (0, 4). *Method:* a cut when the far place is at least 12; otherwise one labelling with a repeatable block of 8 edges, pasted to give n, n+8, n+16, …; sizes 19 to 72 by computer (1,025,193 pairs).

![one block used once, then twice](../../figures/lobster_tail_repeat.png)

The words 002 0 2 … 0 2 0 0 with an odd number of letters 2 are the family of §3 without α-labellings; all their pairs are excluded.

### 5.3 Both ends far from the extremes

Call a word over 0, 1, 2 *irregular* if it contains none of 111111, 202020, 020202.

**Theorem 5 (Proved, computer-assisted; [proof](../proofs/lobster_middle_low_B_26dec.md)).** Take an irregular word, and places for x₁ and x_L (distinct if in one class) that are each at least 23 from the lowest and from the highest place of their class; if both ends are in one class, 17 is enough. Then some α-labelling realises them. No pair is excluded.

An earlier form asks 1,000 places ([proof](../proofs/lobster_middle_26dec.md), also **Proved**) and contains a second statement for both ends in one class (size A), which allows regular stretches. Let p < q. The pair is realised if q ≥ p + 2, p ≥ 16, q ≤ A − 17, provided no beginning and no end of the word with at least 25 vertices is *parity-type* (its letters other than the first three and last three form a stretch 111… or 2020…, or none are left); and if q = p+1, p ≥ 36, q ≤ A − 36, provided no part of the word with at least 25 vertices is parity-type.

![what is settled, and the stack used near the end of the word](../../figures/lobster_middle_low_B.png)

*Idea.* Cut the word into pieces of at least 19 vertices, label each by Theorem 4, and stack them in two, three or four layers of the linear diagram, lifting the ends to their places. Where the count of a class jumps over the needed value, a core of at most 12 vertices from the two ends is inserted between. *By computer at distance 23 and 17:* 251,039 labellings of end pieces of 11 to 18 vertices, 16,926 layouts for 5,248 endings, 130 layouts at the jump; the check program searches nothing. *By hand:* the cuts, both stacks and the room inequalities.

Not covered: places at distance 5 to 22 from an extreme with the ends in opposite classes (5 to 16 in one class); words with a regular stretch of 6 letters and ends in opposite classes; the corners.

## 6. Joining consequences

The supply of places of §4 and §5 feeds Lemma 1. Define:

* **Class C:** caterpillars of maximum degree 3 with no three consecutive marked vertices, and either n ≥ 14,000, or n ≥ 16 with the colour condition of Theorem 2. The *exceptional vertex* is the vertex of degree 2, if there is exactly one.
* **Class K:** caterpillars and lobsters written over 0, 1, 2 with no 000, with at least 19 vertices; a, b are the spine ends and G the size of the class of b.
* A vertex of a word in K is **free** if it is not a or b, and, if a (or b) is a leaf, not one of the next two spine vertices from that end. **(M):** some colour class has both a free vertex of degree 2 and a free vertex of odd degree. (M) holds for every caterpillar with both ends leafed and a bare spine vertex.

**Theorem 6** (Theorem 1 of the proof file) is as stated in §1.1, with A of class C and x not exceptional. In fact it holds whenever y is at distance at most s − 1 from an end of the line in some graceful labelling of B (label or n − 1 − label). **Proved** ([proof](../proofs/new_trees_B_26dec.md)). No step of that file is machine-only; the theorems it cites are computer-assisted. Since all trees with at most 35 vertices are graceful (Fang 2010, by computer), any such tree joined by any edge to a caterpillar of class C with at least 54 vertices, not at its exceptional vertex, gives a graceful tree.

![a tree of 40 vertices built by joining](../../figures/new_trees_join.png)

All of the following are **Proved** (same file).

**Rows.** Start with a graceful tree A₀ and, for i = 1, …, k, join a vertex x_i of A_i to a vertex y_i of A_{i−1}, where A_i, x_i are as in Theorem 6 or the lobsters-by-an-end theorem below, and s_i is the class size of x_i. Let y₁ be at distance at most s₁ − 1 from an end in A₀, and for each i ≥ 2 let either (i) the class of y_i have at most s_i vertices in A_{i−1}, or (ii) A_{i−1} be in K with (M), x_{i−1} and y_i its two spine ends, and s_i ≥ 6. Then the whole tree is graceful, and has an α-labelling if A₀ has one with y₁ on a place at most s₁ − 1. In particular, caterpillars of class C with equal classes, sizes never decreasing, joined in a row by any edges, have α-labellings.

**A lobster in the middle.** Let A be in K with (M), B graceful with y at distance d ≤ G − 1 from an end, O in C with any vertex x′ (if d = G − 1, the class of x′ at least 6). Joining b to y and a to x′ gives a graceful tree, with an α-labelling if B has one with y on place d.

**Lobsters hung by a spine end.** Theorem 6 holds with A in K and x = b, except for the following words, where b takes exactly the places given (S … means: the word begins with 1 or 00, then alternates 2 and 0 up to the ending shown):

| word | n mod 8 | places of b |
|---|---|---|
| 0 1 1 … 1 | n odd | the even ones |
| S … 0 2 (n ≡ 1 mod 4) | 1; 5 | even; odd |
| S … 2 0 (n ≡ 2 mod 4) | 2; 6 | even; odd |
| S … 2 1 and S … 2 0 0 (n ≡ 3 mod 4) | 3; 7 | all; none (no α-labelling) |
| S … 2 1 0 (n ≡ 0 mod 4) | 4; 0 | all; all but the lowest and highest |
| S … 2 1 0 0 (n ≡ 1 mod 4) | 5; 1 | all; all but the lowest and highest |

**A lobster between two arbitrary trees.** Let L be an irregular word of K, P a tree with an α-labelling and x′ at depth e, B a graceful tree with y at distance d from an end. If place e of a and place G−1−d of b are each at least 23 places from both extremes of their class (17 if a, b are in one class, and then distinct), then L with the edges ax′ and by is graceful; it has an α-labelling if B has one with y on place d.

**Doubling.** Say a tree has property P if its classes are equal and every vertex takes every place of its class. Replacing every vertex by two joined vertices and hanging each old edge on either vertex of its two pairs keeps P. So every tree obtained by repeated doubling from a single edge, a tree of class C with equal classes, or a path on an even number of vertices other than 6, has P; and a tree A with P joined by any edge to a graceful tree B with |B| ≤ |A| is graceful (with an α-labelling if B has one and the class of the joined vertex has at most |A|/2 vertices). The doubling is due to Broersma and Hoede (1999, Theorem 3); the formula is Luiz's (2018, pp. 67–68); that doubling keeps α on a balanced contree (the tree of the pairs) is Luiz, Campos and Richter's (2017, Theorem 14; thesis Theorem 4.13); added here are the range of places, the seeds from §4, and the last clause.

**Minimal counterexample.** If some tree is not graceful, a smallest one with N vertices has no edge that cuts off a tree A of class C, at a vertex other than its exceptional one, with |A| ≥ (3N + 2)/5.

The trees built by hanging a caterpillar of class C (or a lobster with at least 21 vertices by a spine end) are not among those of Lapierre and McGuinness 2015 with the strongly graceful trees they name (§8 of the [proof file](../proofs/new_trees_B_26dec.md); for 19 and 20 vertices nothing is claimed).

## 7. Open questions

1. **The strip.** Theorems 4 and 5 cover places within 4 of an extreme, or at least 23 (17) away. Is every pair with ends in the strip 5 to 22 (5 to 16 in one class) realised, unless excluded? Is every word with a regular stretch? **Conjecture** (one writer each, not refereed): the 1,000 of the earlier form of Theorem 5 can be 250 or 125.
2. **Three bare spine vertices.** All placement theorems forbid three consecutive spine vertices without a branch. Theorem 1 does not. What can chosen vertices take then? For caterpillars with 16 to 31 vertices the Observation of §4 finds no new exception but the paths.
3. **Maximum degree 4.** Do Theorems 1, 4 and 5 have analogues for lobsters with at most 4 edges per vertex? A repository claims the weaker *graceful* (not peer reviewed). **Observation:** in depth sets of rooted trees with at most 4 edges per vertex the exceptions still grow at 17 vertices.
4. **Three levels.** Call the *levels* of a graceful labelling the heights of a map that makes every edge go up by exactly 1 from its smaller to its larger label. Two levels for every tree is the gracious (near-α) conjecture, known and open. **Observation** (all trees with at most 16 vertices, one program, not refereed): for every tree and every leaf, some graceful labelling with at most three levels lets that leaf be deleted and its label closed up, leaving a graceful labelling. With two levels this **Fails** at 7 vertices (the spider with three paths of 2 vertices).
5. **Which label next to 0?** **Fails** at 15 vertices (complete search, one program): "every vertex of every tree can get a label at distance 0 or 1 from an end in some graceful labelling". A vertex joined to the centres of two stars with 9 and 3 leaves needs distance 2. **Observation:** the statement holds for all trees with at most 14 vertices.

## 8. Computations

A reader must trust the following programs. Each check verifies every labelling it uses from the definition; "searches" means a program also searches for labellings. Commands are from the repository root. Some tables are not in the repository; see the note after the table.

| Theorem | Program folder | Command | Trusted computation |
|---|---|---|---|
| 1 | [check_subcubic_lobster_alpha](../proofs/check_subcubic_lobster_alpha/) | `cd notes/proofs/check_subcubic_lobster_alpha && python3 check.py && python3 five.py` | closure of 19,619 states; 1,044 labellings; no search |
| 2 | [check_surplus2](../proofs/check_surplus2/), [`src/catpos`](../../src/catpos/), [surplus2_A](../../tools/meet/referee/surplus2_A/) | §11 of the proof file; `sh tools/meet/referee/surplus2_A/run.sh build` (tables about 2 GB); `cd src/catpos && sh small2.sh 16 31` | base 16 to 97 vertices, two sets of programs without shared code; reader's program also follows the hand text on 30,202,519 pairs (65 to 300 vertices, 0 failures) and built 67,995 labellings |
| 3 | [check_inner](../proofs/check_inner/) | `cd notes/proofs/check_inner && sh run.sh /tmp/inner` (needs numpy, scipy, highspy, python-flint, gmpy2) | finite facts on short pieces by two programs; about 210,800 linear certificates verified in exact fractions by two checkers. The certificates come from one search: verified, not re-found. Whole labellings built and tested to 39,842 vertices |
| A | [check_aprime26](../proofs/check_aprime26/) | `cd notes/proofs/check_aprime26 && sh run.sh` (`TOP=57` for the full base) | base 17 to 84 by three programs; short-piece lemma 13,305,134 demands |
| B | [check_aprime](../proofs/check_aprime/) | `cd notes/proofs/check_aprime && sh run.sh`; second base: `tools/check_all.sh full tB-second` (builds the tables, then [`base_A/nbase.cpp`](../../tools/meet/referee/base_A/nbase.cpp)) | base 18 to 94 vertices, two programs |
| 4, letters 012 | [check_lobster_anyletters](../proofs/check_lobster_anyletters/) | `sh notes/proofs/check_lobster_anyletters/run.sh DIR` | step: 276 cases, 1,096,214 branches; 259 words for the count; base 19 to 37; 35,796 whole labellings at 38 to 164 vertices |
| 4, letters 0123 | [check_lobster_deg3](../proofs/check_lobster_deg3/) | `sh notes/proofs/check_lobster_deg3/run.sh DIR` | step 215,348,272 readings; base 22 to 53 (the command covers 41 to 53, see below); at least two programs at every size; 18,811 whole labellings at 54 to 120 |
| long tails | [check_lobster_tails](../proofs/check_lobster_tails/) | `sh notes/proofs/check_lobster_tails/run.sh DIR` | pairs at 19 to 72 vertices, 119,552 at 73 to 80, cuts at 47 to 54; three programs agree |
| 5 | [check_lobster_middle_low](../proofs/check_lobster_middle_low/), [check_lobster_middle](../proofs/check_lobster_middle/) | `sh notes/proofs/check_lobster_middle_low/run.sh DIR`; same for `check_lobster_middle` | the lists of §5.3; end tables of 408,706 layouts (1,000 version) |
| 6 | [check_new_trees](../proofs/check_new_trees/) | `sh notes/proofs/check_new_trees/run.sh` | tests of the hand proof only; nothing machine-only |

**All checks at once.** `tools/check_all.sh quick` (reduced sizes, under 10 minutes on 4 cores) or `tools/check_all.sh full`; results of a run are in [CHECKS.md](CHECKS.md).

**What cannot be rerun from the repository alone.** Five checks (Theorem 4 in both forms, the long tails, Theorem 5 in both forms) first fetch files from a private store (`SCRATCH_URL`) and stop at once without it; with `SCRATCH_DIR` set they read a local copy of the files instead. The four that no check remakes are in the repository, in [`data/`](data/README.md): with them Theorem 4 for letters 0123 can be rerun from the repository alone. All nine must be deposited with the note ([sizes and checksums](DEPOSIT.md)):

| File in the store | Needed for | Can it be made again from the repository? |
|---|---|---|
| `lobster/lob_anyletters_B_blocks.gz`, `lobster/lob_anyletters_B_labels.gz` | 4, letters 012; Theorem 5 with `MAKE=1` | yes, `MAKE=1` (about 14 minutes) |
| `deg3/certificate.gz`, `deg3/readerB_labels.gz` | 4, letters 0123 | not by the check; the first by the first writer's programs ([`DEG3.md`](../../src/lobster/DEG3.md) §10) |
| `lobster/lob_tails_refA_blocks.gz`, `lobster/lob_tails_refA_blocks59.gz` | long tails | not by the check; the referee's programs `loops` and `rest` made them |
| `lobster/lob_tails_B_small.gz` | long tails | yes, `MAKE=1` (about 15 minutes), given the two files above |
| `lobster/lob_middle_low_B_small.txt.xz` | 5 (23 and 17 places) | yes, `MAKE=1`, given the first row |
| `lobster/lob_middle_B_end.tgz` | 5 (1,000 places) | yes, `MAKE=1` (about 5 minutes) |

The check for letters 0123 does the step and the base from 41 to 53 vertices. The base from 22 to 40 vertices is in two other sets of programs, the first writer's (`DEG3.md` §10) and the referee's ([report](../../tools/meet/referee/lobster_deg3_A.md) §9), and the second also reads the certificate.

**Independence.** The programs for different readers share no code where the proof file says so; several share the text from which they were written, and some share a search routine or use another's output as a hint. Each proof file has a section listing what is and is not independent.

[^diagram]: The earliest drawing of a graceful labelling in this form that we found is Figure 1.1(c) of Alemany-Puig, Esteban and Ferrer-i-Cancho ([arXiv:2312.04487](https://arxiv.org/abs/2312.04487), 2023), who use it in their introduction to relate graceful labellings to linear arrangements; they do not study moves on the diagram, such as sliding an arc along the line or cutting and stacking diagrams, which is how it is used here.

## 9. References

* L. Alemany-Puig, J. L. Esteban, R. Ferrer-i-Cancho, Maximum linear arrangement: exact algorithms for specific classes of graphs and approximation algorithms for wide classes of graphs, [arXiv:2312.04487](https://arxiv.org/abs/2312.04487), 2023.
* D. Anick, Counting graceful labelings of trees: a theoretical and empirical study, *Discrete Appl. Math.* 198 (2016) 65–81, [doi](https://doi.org/10.1016/j.dam.2015.05.031).
* G. Brinkmann, S. Crevals, H. Mélot, L. Rylands, E. Steffen, α-labelings and the structure of trees with nonzero α-deficit, *DMTCS* 14:1 (2012) 159–174, [link](https://dmtcs.episciences.org/569).
* L. Brankovic, C. Murch, J. Pond, A. Rosa, Alpha-size of trees with maximum degree three and perfect matching, *Proc. AWOCA 2005*, 47–56.
* C. Barrientos, S. Minion, New α-trees and graceful unions of α-graphs and linear forests, *JCMCC* 108 (2019) 205–220.
* H. J. Broersma, C. Hoede, Another equivalent of the graceful tree conjecture, *Ars Combin.* 51 (1999) 183–192.
* R. Cattell, Graceful labellings of paths, *Discrete Math.* 307 (2007) 3161–3176.
* W.-C. Chen, H.-I. Lu, Y.-N. Yeh, Operations of interlaced trees and graceful trees, *Southeast Asian Bull. Math.* (1997) 337–348.
* F. R. K. Chung, F. K. Hwang, Rotatable graceful graphs, *Ars Combin.* 11 (1981) 239–250.
* W. Fang, A computational approach to the graceful tree conjecture, [arXiv:1003.3045](https://arxiv.org/abs/1003.3045).
* R. Frucht, Nearly graceful labelings of graphs, *Scientia* 5 (1992–93) 47–59 (as reported in Gallian's survey).
* J. A. Gallian, A dynamic survey of graph labeling, *Electron. J. Combin.*, Dynamic Survey DS6.
* C. Huang, A. Kotzig, A. Rosa, Further results on tree labellings, *Utilitas Math.* 21C (1982) 31–48.
* A. Kotzig, On certain vertex-valuations of finite graphs, *Utilitas Math.* 4 (1973) 261–290.
* E. Krop, Lobsters with an almost perfect matching are graceful, [arXiv:1402.3994](https://arxiv.org/abs/1402.3994).
* G. Lapierre, S. McGuinness, Constructing trees with graceful labelings using caterpillars, *JCMCC* 94 (2015) 313–321.
* S. Li, [arXiv:2610.34877](https://arxiv.org/abs/2610.34877), 2026.
* A. G. Luiz, C. N. Campos, R. B. Richter, On α-labellings of lobsters and trees with a perfect matching, Technical Report IC-17-14, Institute of Computing, Unicamp, August 2017.
* A. G. Luiz, *Graceful labellings and neighbour-distinguishing labellings of graphs*, doctoral thesis, Unicamp, 2018.
* A. G. Luiz, C. N. Campos, R. B. Richter, *Graphs Combin.* 36 (2020) 1655–1673, [doi](https://doi.org/10.1007/s00373-020-02226-0).
* A. G. Luiz, C. N. Campos, R. B. Richter, On α-labellings of lobsters and trees with a perfect matching, *Discrete Appl. Math.* 268 (2019) 137–151, [doi](https://doi.org/10.1016/j.dam.2019.05.004).
* Makadia, Karavadiya, Kaneria, Graceful centers of graceful graphs and universal graceful graphs, *Proyecciones* 38 (2019) 305–314.
* D. Morgan, All lobsters with perfect matchings are graceful, Univ. Alberta TR05-01, 2005.
* Panigrahi, Mishra, Larger graceful and interlaced lobsters obtained by joining smaller ones, *Southeast Asian Bull. Math.* 33 (2009) 509–525.
* A. Rosa, On certain valuations of the vertices of a graph, in *Theory of Graphs* (Rome 1966), 1967, 349–355.
* Sethuraman, Murugan, *Electron. Notes Discrete Math.* 53 (2016) 133–147.
* Shan, Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295).
* D. A. Sheppard, The factorial representation of balanced labelled graphs, *Discrete Math.* 15 (1976) 379–388.
* W. C. Shiue, H. C. Lu, Trees which admit no α-labelings, *Ars Combin.* 103 (2012) 453–463.
* A. Younso, A finite certificate for graceful labelings of subcubic lobsters, [hexagon 2611.01156v1](https://hexagonmath.org/2611.01156v1), 2026, not peer reviewed; table: [Zenodo 23932907](https://zenodo.org/records/23932907).
* A. Younso, Every sufficiently large tree is graceful, [hexagon 2612.01789v4](https://hexagonmath.org/2612.01789v4), 2026, not peer reviewed.

A table of every statement, its status, proof file, check command and nearest earlier result is in [RESULTS.md](RESULTS.md).
