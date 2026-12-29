# α-labellings of lobsters with at most 4 edges per node, one of two branches a single leaf (reader B, 29 Dec 2026)

**Status: Proved** (README §43.6, last part; referee A stood, reader B passed, the helm read it and reran the rows, the walk and 300 whole trees).
**Reader B's check: passed** (29 Dec 2026). Computer-assisted: the proof uses a table of 31,166 labelled stretches and two finite checks (§7). One command: `sh tools/meet/referee/work_alpha4_2_B/run.sh` (about 15 minutes, one core, about 4 GB). This page is meant to be read on its own.

**Theorem.** Let T be a tree with a path P (the *spine*) such that every node is within 2 steps of P, and at every node of P what hangs off the path is: nothing, or one branch with at most 3 leaves on it,
or two branches of which one is a single leaf and the other has at most 3 leaves on it. Then **T has an α-labelling exactly when it does not have the parity property (§3) and is not one of 30 trees** of 8 to 15
nodes (picture and list, §8).

(A *branch* at a spine node u is a neighbour v of u off the spine together with v's other neighbours, which are leaves; "leaves on it" counts those. A branch with no leaf is a single leaf.) In other words:
every node has at most 4 edges, every node is within 2 steps of the path, and a spine node with two branches has a single leaf as one of them. In particular, for these lobsters Question 6.2, part 1, of
Brinkmann, Crevals, Mélot, Rylands and Steffen (2012: is the parity property the only obstacle for large trees of maximum degree 4?) has the answer **yes**, already from 16 nodes on.

![what may hang at a spine node, and the 30 exceptions](../../figures/lobster_deg4_nine_letters.png)

## 1. α-labellings as numbers inside each colour

A tree with m edges has m+1 nodes. A *graceful labelling* numbers the nodes 0…m, each once, so that the differences along the edges are 1…m, each once. It is an *α-labelling* if some k lies between the two
ends of every edge (one end ≤ k, the other > k).

Colour the nodes in two colours so that every edge joins two different colours. A **sum labelling** numbers each colour separately, 0, 1, …, size−1, so that the sums along the edges are 0, 1, …, m−1, each once.
A node's number in it is its *own number*.

**Lemma 1.** T has an α-labelling iff it has a sum labelling. *Proof.* In an α-labelling the nodes ≤ k form one colour L and the others H. Give x in L the own number k−f(x) and y in H the own number f(y)−k−1.
Then |f(y)−f(x)| = 1 + own(x) + own(y), so differences 1…m are sums 0…m−1. The formulas can be undone, with k = |L|−1. ∎

## 2. Words

**Lemma 2.** In the theorem the spine can be chosen with a leaf of T at each end.
*Proof.* Let u be an end of P that is not a leaf (T has at least 2 nodes). Then u has a neighbour v off P; add v to P. The other neighbours w of v are leaves (anything beyond w would be 3 steps from the old P), at most 3.
What hangs at u has lost one branch, which is still allowed. If v has no such w, v is a leaf. Otherwise add one w to P as well: what remains hanging at v is at most 2 single leaves, which is allowed. ∎

So T is read along its spine u₀, u₁, …, u_k, u_{k+1}. The first leaf u₀ is the **cap**. Each later spine node gets one **letter** for what hangs on it:

| letter | `e` | `d` | `a` | `b` | `c` | `0` | `1` | `2` | `3` |
|---|---|---|---|---|---|---|---|---|---|
| branches, by their number of leaves | none | {0} | {1} | {2} | {3} | {0,0} | {0,1} | {0,2} | {0,3} |
| nodes (spine node included) | 1 | 2 | 3 | 4 | 5 | 3 | 4 | 5 | 6 |

The word of T is w = v`e`: the letters of u₁…u_k, then `e` for the far end leaf u_{k+1}. The tree has 1 + (sum of the node counts of the letters of w) nodes. Conversely every word over the nine letters ending in `e` is a tree of the class.
(The one-node tree needs no word and has an α-labelling.) Two letters can be **added** when the union of their branch lists is again a letter: `e`+x = x, `d`+`d` = `0`, `d`+`a` = `1`, `d`+`b` = `2`, `d`+`c` = `3`.

## 3. The parity property

T (at least 2 nodes) has the **parity property** when one colour has only nodes with an even number of edges, the other only nodes with an odd number, and m(m−1)/2 − l(l−1)/2 is odd, l being the size of the odd colour.

**Lemma 3** (Brinkmann et al. 2012, Theorem 1.1). Such a tree has no α-labelling.
*Proof.* In a sum labelling the sum of all edge sums is m(m−1)/2; counted node by node it is Σ (edges at v)·own(v). Mod 2 the even colour gives nothing and the odd colour gives Σ own(v) = l(l−1)/2. So m(m−1)/2 ≡ l(l−1)/2. ∎

**Lemma 4.** A tree of the class has the parity property iff its word is x₀ y₁ x₁ y₂ x₂ … y_t x_t `e` with every x in {`e`,`0`}, every y in {`a`,`c`} and **t odd**. (So a word containing `3` never has it.)
*Proof.* The leaves u₀ and u_{k+1} have one edge, so their colour is the odd one. Hence u₁ is even, u₂ odd, and so on.
* A spine node in the even colour has 2 or 4 edges: no branch, or two. Each branch node is in the odd colour, so has 1 or 3 edges, so 0 or 2 leaves on it; with 2 it would have leaves in the even colour with 1 edge. A branch node with 3 leaves has 4 edges, even, in the odd colour. So both branches are single leaves: `e` or `0`.
* A spine node in the odd colour has 3 edges: one branch. The branch node is in the even colour, so it has 2 or 4 edges: 1 or 3 leaves: `a` or `c`.
* u_{k+1} is odd, so k is odd and the word has the form above. Conversely in a word of this form every node has the right number of edges for its colour.

Count. Let e, z, a, c be the numbers of `e` and `0` among x₀…x_t and of `a` and `c` among the y's, so e+z = t+1 and a+c = t. The even colour holds the t+1 nodes x and the t branch nodes at y's: 2t+1 nodes. Counting nodes, m = 1+e+3z+3a+5c, which with
e+z = t+1 = a+c+1 equals 2(e+a)+4(z+c). Then l = m+1−(2t+1) = 2e+4z+2c. Both m and l are even, so m(m−1)/2 ≡ m/2 ≡ e+a and l(l−1)/2 ≡ l/2 ≡ e+c (mod 2). They differ by a+c = t (mod 2). ∎

## 4. Blocks and the two joins

A **block** (p, w, q) is a sum labelling of the stretch with word w (w's spine nodes in a path, with their branches) in which the first spine node has own number p and the last spine node has own number
(size of its colour) − 1 − q. A **cap block** (w, q) is the same for the cap joined to the stretch w, with only q recorded. We call q the **place** where the last spine node ends.

**The table.** [`rows_0123abcde.txt.xz`](../../src/lobster/deg4/auto3/rows_0123abcde.txt.xz) (278 KB; SHA-256 unpacked `0cf9224775d274e1dc9f033c897f5c16908fb19c6c8f12c345c1806db9da9104`), 31,166 lines:
`B p w q 1 numbers` is a block (26,758 lines), `T S w q 1 numbers` a cap block (4,408). `numbers` are own numbers, listed: the cap (in `T` lines), then for each letter the spine node, then each branch node followed by its leaves, the branches in the order of the table in §2.
(The colour changes at every step along an edge.)

**Turning round.** Replacing every own number by (size of its colour) − 1 − (own number) turns edge sum s into m−1−s, so it gives a sum labelling again, and it swaps "p from the bottom" with "q from the top". So
(a) a block (p, w, q) is also a block (q, w reversed, p); (b) a cap block (w, q) whose cap has own number r is also a block (q, (w reversed)`e`, r), the old cap being the last spine node.
The **blocks** used below are the table's blocks, its cap blocks, and these turned ones (62,332 in all).

**Ring join** (Younso, hexagon 2611.01156). Let a tree S have a sum labelling whose last spine node x ends on place q, and let (q, w, q′) be a block with first spine node f. Joining x to f by a new edge gives a sum labelling of the longer tree, ending on place q′.
*Proof.* Let I be the number of nodes of S, E be x's colour in S, F the other, so own(x) = |E|−1−q. f goes into colour F. Add |F| to the own numbers of the block's nodes of f's colour and |E| to those of its other colour: each colour is again numbered 0, 1, …. The block's edge sums rise by |E|+|F| = I, so they are I, I+1, …; S has 0…I−2.
The new edge has (|E|−1−q) + (|F|+q) = I−1. The block's last spine node keeps its distance from the top of its colour. ∎

**Shared-node join** (the idea is from the degree-four repository of sparklesviii23; none of its code or data). Let S end on place 0, and let (0, w, q′) be a block whose first letter can be added to the last letter of S. Make x and f one node. This gives a sum labelling of the longer tree, with the two letters added, ending on place q′.
*Proof.* own(x) = |E|−1 and own(f) = 0. Add |E|−1 to the block's numbers in f's colour and |F| to those in the other. x and f agree; the other block nodes get new numbers, without gaps. Block sums rise by |E|−1+|F| = I−1, so they are I−1, I, … after S's 0…I−2.
In either colour, the last spine node's number and the size of its colour rise by the same amount, so q′ is kept. ∎

Both proofs use of the letters only that the two branch lists add up to a letter.

## 5. Chains, and reading a word letter by letter

A **chain** starts with the cap alone (one node, own number 0: place 0) or with a cap block, and goes on by ring joins (block entry p = current place) and shared-node joins (current place 0, p = 0, at least one letter already there). It *spells* the word obtained by writing the letters one after the other, adding the two letters at each shared join. By §4, **a chain spelling w = v`e` gives an α-labelling of the tree of w**.

A **configuration** is either *done q* (a chain built so far ends exactly here, on place q) or *open (h, u)*: a block with entry h (a number p, or "cap") is part way; u ≠ empty, or h = cap, is what has been read of it, and some block with entry h has u as a proper beginning.
The start set is S₀ = {done 0, open (cap, empty)}.

**Step.** To read a letter λ from a set S:
1. *Sources:* every open (h, u) in S; and (p, empty) for every done p in S.
2. Z is the smallest set of letters μ with: some source (h, u) has a block at h with word uμ and exit place 0; or μ = μ₁+μ₂ with μ₁ in Z and a block (0, μ₂, 0). (Z records what can already sit on the current spine node with a block ending there on place 0.)
3. Every source reads λ; and for every way λ = μ₁+μ₂ with μ₁ in Z, the source (0, empty) reads μ₂. When a source (h, u) reads κ: if some block at h has uκ as a proper beginning, put open (h, uκ) in the new set; if (h, uκ, q) is a block (or (uκ, q) a cap block for h = cap), put done q in.

**Lemma 5.** (a) If reading v and then `e` from S₀ gives a set containing a done, then some chain spells v`e`. (b) A larger set S gives a larger (or equal) new set.
*Proof.* (a) Each configuration is produced only as described by a chain of joins (induction on the letters). (b) Every clause asks only for the presence of members of S. ∎

**Parity state.** To know whether v can still be a parity word, keep κ(v): start *X-even*. In X-t a letter `e` or `0` leads to Y-t; in Y-t a letter `a` or `c` leads to X-(1−t); every other letter leads to *never*, which stays. By Lemma 4, v`e` is a parity word iff κ(v) = Y-odd.

**States.** After v, let n(v) = 1 + the node counts of v's letters; the tree of v`e` has n(v)+1 nodes. The state of v is (S(v), κ(v), min(28, n(v))). It is **good** if reading `e` from S gives a done, or n ≤ 26, or κ = Y-odd.
(S′, κ′, n′) **covers** (S, κ, n) if S′ ⊆ S, n′ ≥ n, and κ′ = κ or κ′ = never.

**Lemma 6.** Let a family 𝓕 of states contain a state covering that of the empty word, contain only good states, and, for each member and each letter, contain a state covering the successor. Then every word v`e` is spelled by a chain, or has at most 27 nodes, or is a parity word.
*Proof.* Covering passes to successors: the set by Lemma 5(b), n because both gain the same nodes, κ because equal kinds stay equal and *never* stays *never*. Covering is also transitive. So by induction the state of every v is covered by some member (S′, κ′, n′). It is good. If reading `e` from S′ gives a done, so does reading it from S(v) (Lemma 5). If n′ ≤ 26 then n(v) ≤ n′. If κ′ = Y-odd then κ′ is not *never*, so κ(v) = Y-odd. ∎

(The condition n′ ≥ n cannot be dropped: a state with fewer nodes may be good only because it is small. Following only states that are not covered is the antichain method of De Wulf, Doyen, Henzinger and Raskin, CAV 2006.)

## 6. Conclusion

**Proof of the theorem.** Parity trees have no α-labelling (Lemma 3). Take any other tree of the class and a word v`e` of it (Lemma 2). If it has 28 nodes or more, Machine Lemma A and Lemmas 6 and 5(a) give a chain, hence an α-labelling (§5, Lemma 1).
If it has at most 27, Machine Lemma B gives an α-labelling unless the tree is one of the 30, which have none. ∎

## 7. The two machine lemmas

**Rows.** All 31,166 lines, tested from the definition as sum labellings and as α-labellings: 0 wrong. The turned blocks are tested too.

**Machine Lemma A.** With the blocks of §4, a family 𝓕 as in Lemma 6 exists.
*The check:* start with the state of the empty word; take the states one at a time, smallest sets first; for each state kept, test that it is good, and form its nine successors; keep a successor unless a state already kept covers it. The run ends when nothing is left to take.
To make it small, open configurations with the same remaining continuations (same exit places for every further word) are treated as one; they behave the same under every step.
Reader B's program (one thread): **360,383 states kept, 0 refused, about 20 seconds.** The number depends on the program's order of work; only "0 refused" is used.

**Machine Lemma B.** (i) Of the 260,264,291 words with at most 27 nodes, all but 389 are spelled by a chain (each word is read as in §5). (ii) The 389 are 196 different trees; 72 of them have the parity property (202 words), tested from the degrees as in §3.
(iii) 94 of the other 124 (14 to 27 nodes) have an α-labelling, found by search and tested from the definition ([`witnesses.txt`](../../tools/meet/referee/work_alpha4_2_B/witnesses.txt)). (iv) The remaining **30 have none**: two complete searches of this reader (numbers inside each colour, node by node; differences placed from m down), and, independently, referee A with a SAT solver.
They are listed with all their words in [`exceptions.txt`](../../tools/meet/referee/work_alpha4_2_B/exceptions.txt).

**Also checked by program** (not needed by the proof):
* Words against the class (Lemma 2): all trees with at most 4 edges per node grown leaf by leaf, class decided on every path: the same trees as the words give, at every size 2 to 17 (14,943 at 17).
* Lemma 4: all 1,109,769 words of at most 20 nodes, parity from the degrees against the word form: 37 have the property, no mismatch.
* 1,000 whole trees (random, periodic, few letters, long bare stretches; up to 1,924 nodes) built from the rows by the joins of §4 and tested from the definition: 0 wrong; 22,863 ring joins and 14,125 shared joins, 2,799 of the latter on a node with letter `3`.
* Controls: without the rows that use `3`, and without every 20th row, the walk of Lemma A refuses words (of 28 nodes and more).

**How independent.** The programs in [`work_alpha4_2_B`](../../tools/meet/referee/work_alpha4_2_B) were written from §§1–7 of this page (first drafted from the eight-letter proof file) before any program of the authors or of referee A was opened, with two exceptions seen by accident and not used beyond the file format: the first five lines of `check_rows.py` (what the fields of a row mean, and the letters) and the script `check.sh`.
After the results were in, the list of 30 was compared with referee A's: same count at every size, and 24 of the 30 are the exceptions of the eight-letter theorem (README §43.6), compared tree by tree.

**What is by hand and what is machine only.** By hand: Lemmas 1 to 6 and the theorem from the two machine lemmas; also the words in `e`, `d`, `0` alone, which are caterpillars (Rosa 1967: all have α-labellings; Classical).
Machine only: the rows exist; Machine Lemma A; Machine Lemma B, including that the 30 have no α-labelling (trees of at most 15 nodes; no written argument was found or seriously sought here, so this remains a search). No machine part was replaced by hand. In Lean since (29 Dec 2026): [`lean/Lobster4Nine`](../../lean/Lobster4Nine/README.md).

## 8. The 30 trees, credits, words

By size 8 to 15: 2, 2, 5, 5, 6, 4, 4, 2. One word of each (the picture's order; the words end in `e`):

| nodes | words |
|---|---|
| 8 | `eade` `e1ee` |
| 9 | `ebde` `e1de` |
| 10 | `eebde` `eb0e` `e10e` `dbde` `e2de` |
| 11 | `eeb0e` `ee2de` `db0e` `e20e` `d2de` |
| 12 | `eec0e` `ee20e` `eabde` `dc0e` `010e` `d20e` |
| 13 | `dec0e` `eab0e` `020e` **`ee30e`** |
| 14 | `eedc0e` **`de30e`** **`ed30e`** **`030e`** |
| 15 | **`eed30e`** **`dd30e`** |

The six in bold need the letter `3` (every word of theirs contains it); the other 24 are those of the eight-letter theorem. (`010e` and `020e` also have words with `3`, `e30e` and `d30e`: the same trees with another spine.)

Credits: ring step, Younso (2611.01156); shared-node join, the idea of sparklesviii23; antichains, De Wulf et al. (2006); parity criterion, Brinkmann et al. (2012).

| Handle | Plain meaning | Example |
|---|---|---|
| spine, cap | the path the tree is read along; its first leaf | §2 |
| letter, word | what hangs on one spine node; the letters in order | `ae` is a path of 2 nodes hung at the middle of a path of 3 |
| own number | a node's number counted within its colour | §1 |
| block, place | a labelled stretch of spine; how far from the top of its colour its last spine node is | `B 0 0 0` is a spine node with two leaves, own number 0, place 0 |
| chain, configuration, state | blocks joined in a row; where one reading of the word may stand; all of those together, with kind and size | §5 |
