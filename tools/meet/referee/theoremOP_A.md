# Referee A: one giant pile (Theorem OP), first hostile read (2 January 2027 UTC)

Read: [`zero_one_pile.md`](../../../notes/zero_one_pile.md), [Theorem F](../../../notes/proofs/few_nonleaves_number_B.md) (all of it, closest at §2),
[Theorem Z](../../../notes/proofs/theoremZ_B.md). No paper was opened (Folz and Superdock only through our pages). AI reader.

## Verdict

**Theorems 1 and 2 stand, but only after mending Lemma 1. As written, Lemma 1 has three defects.** All three have short mends (§1), given here in
outline; reader B has to write them out. No counterexample to either theorem was found, and no tree outside the two-star family fails in exact
search for any pile of 1 to 24 leaves (rests to 9 nodes). The word Proved does not apply yet.

| item of the brief | finding |
|---|---|
| 1. Lemma 1 | **mended** (three mends) |
| 2. Theorem 1, Theorem Z re-read | sound, given Lemma 1 |
| 3. Lemma 2 | sound |
| 4. Lemmas 3, 4, 5 | sound; one bound left unsaid |
| 5. Theorem 2, corollary | sound, given Lemma 1 with mend (c), which also secures u ≤ N/4 |
| 6. small sizes | exceptions only at two stars (and at an empty pile) |

## 1. Lemma 1

**(a) The statement is false for arbitrary round roots.** Forest: a root ρ with one leaf, and a second, bare root ρ/2 (or ρ/2 forbidden). The leaf y
needs |ρ − y| = y, so y = ρ/2. *Mend:* every root other than 0 is chosen from a range with far more than s round values, and the choice is made
against the numbers present, their doubles up to 2^51, and the forbidden list. In every use the root is free (y; y′ through w; z + u through z), so
nothing else changes. Also: t = k/2, the number of f′ in Theorem Z's case B1, is a small forbidden number, not "of size at least cN". It is one more
excluded value for each choice.

**(b) "Heads stay high" is lost, or place 9 has no good filling.** The second filling is "connection, head, path of three, head, cuts": the path of
three sits at places 9 to 11, its x at place 9. The page does not say how large that x is.

* If x is in (2F, 3F), as in F's other paths of three: each second filling lowers the head by up to 6F on top of F's 12G_i. A chain of heads has about
  log ℓ links, every link may carry a forest's m, and heads start at 10⁴F and must exceed 8400F. After about 260 such links the bound fails. That
  needs more than about 2^260 paths, but the theorem is for every s.
* If x is of size G_i, like a cut: place 9 holds a small number in both fillings (cut x in the first, path-of-three x in the second).

*Mend:* drop the second filling. Choose w **at the moment m gets its number**, not later. Only w ≡ G (mod Δ) is needed for y′ = G − y − w to be
round, and G's remainder can be fixed in advance. Then a small m costs nothing: at that stage few numbers exist (F's count of σ), so (m/8, m/4) has
room. y and hence y′, l = G − y, l′ = y + w are chosen later. F's paths of 14 nodes then serve unchanged.

**(c) A circle in the order.** "First head: … with H₀ = ρ at a root ρ." Take a forest of two even branches A, B at one head G, as in Lemma 2. B has a
downward path of 20 nodes; A has 19, enough for F to choose a path with a connection in it. Then the only tree that qualifies is B, so H₀ = y′.
y′ = G − y − w, w depends on m, m is a node of A, and m's number depends on the head A's connection goes to, which comes from H₀. Taking the deeper
branch as A does not settle every case (A loses w and w*). *Mend:* **the first head is always the number 10⁴F**, whatever the root. At a root ρ ≠ 0
begin with a path of three x, ρ − x, ρ − 2x = H₀, that is x = (ρ − H₀)/2 (with ρ ≡ H₀ mod 2Δ), then continue as F does from a₁ = H₀. Choose paths
only in trees with a downward path of 23 nodes; the others are short forests (height at most 22, inside F's 51). Then no head depends on any root,
and every root is fixed before its own tree is numbered.

Mend (c) is also what Theorem 2 needs: with H₀ = y′, near N, a node u on a connection could be about y′/2, above N/4.

**The rest of the list of changes** I followed and accept: one list of paths by weight; ϵ = −1 from a start p up to about N (then v ≈ p/3, and the
identities to exclude are the same as F's, the slopes being unchanged); forbidden numbers add a linear number of excluded values. One thing to write
out: the children of a root ρ ≠ 0 are pairs and halves, not "numbers in (2F, 3F)".

## 2. Theorem 1 and Theorem Z's induction

* **Where Z uses a fixed rest:** only in Lemma 2's induction (η and N₀ as the worst of finitely many trees) and in "at most |T| numbers in use".
  Here there is no induction on the tree: everything closes at once, and one kernel with at most one extra unit is numbered by a row. The second use
  becomes a count linear in s.
* **Even branch for leaf:** an even branch at any large number h is an even number of even branches below h, so Lemma 2 at h closes it. This covers
  G − y, h − y, h − a₃, N − y and the rest, none of which is round. Lemma 1 alone would not: halves occur inside even branches at nodes on a path.
* **Cases.** b, c1, c2: a second leaf-like branch in D(1) that is not a single leaf is a unit "two leaves" at its root, and there are rows for it
  (R25, R70, R33, R78). c3: a chain with k ≥ 1 carries an odd node at depth 2 of a branch at v (Lemma 4) or at distance 3 from p (absorber). Confirmed.
* **N odd.** B1: v has no leaf child after the peel, so every child of v has children; case 1 and case 2 both read correctly with kids that are even
  branches, and f′ may be a leaf. B3 by formula needs *bare* legs (c is on −1, where pairs do not work). A leg that is not bare is a leg plus a unit
  "two leaves" and goes to R43 or R48. The page says this; it is right.
* **Program:** all trees with at most 11 nodes off the pile (p counted), N in four classes, and 1,500 random larger rests: every case found a
  construction or was the two-star exception.

## 3. Lemmas 2 to 5, Theorem 2

* **Lemma 2, smallest case:** A = root with two kids, one a node w with two leaves, one a leaf w*. Here m is the root, m = y. Numbers y, y′, w, y − w,
  G − y, y + w; lengths G − y, y + w, y − w, w, y′ = G − y − w, y. The same six, distinct for w < y/4 and y small against G. Two single leaves are the
  first case (y, G − y, y ≠ G/2). "Lowest" must mean deepest, so that w* is a leaf or a star.
* **Lemma 3** and its special case u = y: identities right. u ≠ p is needed (else m = z) and is given by "distance at least three from p".
* **Lemma 4:** right. **Unsaid:** for content 2 the single b₂ sits at the head a₂ = 2y, so Lemma 3 needs 2z + u < 2y; choose a₁ small enough that y is
  large against z. My builder's first version took y small and got a negative number.
* **Lemma 5**, the start of Theorem 2, and the corollary (a bare path of k ≥ 4 nodes at p has w three or more from p): right. u ≤ N/4: "two thirds
  of that m" is off by O(F) for a connection starting at m (A is about 2m/3), which costs nothing.

## 4. Small sizes (exact search, [`exact.cpp`](theoremOP_check/exact.cpp))

> **Observation.** For every rest with at most 9 nodes (p counted, no leaf at p) and every v ≠ p that is no leaf, and **every pile of 0 to 24
> leaves**, there is a graceful labelling with 0 on v, except: two stars joined at v (periodic failures, as the divisor rule says), and six rests at
> distance 2 with an **empty** pile.

So from one leaf on, at these sizes, with or without an absorber, v next to p or further. No case was left undecided. This is wider in the pile than the
page's Observation (twelve sizes near 16,000,000) and narrower in N. It does not test H.

## 5. The writer's programs

[`run.sh`](../../../src/glue/one_pile/run.sh) (short form) re-run: same table, 2 minutes. `run.sh long` (9 nodes) was not run. Like mine, its
constructions use very large N and random free numbers, so nothing by either of us tests Lemma 1 or H.

My checks: [`theoremOP_check/run.sh`](theoremOP_check/run.sh), 6 minutes, one thread. [`build.py`](theoremOP_check/build.py) was written from the
pages before I ran the writer's programs, and I did not read their Python. It takes the 82 rows from Theorem Z's table.

## 6. My own lead: a dead end

Lemma 2 could be dropped if Lemma 1 took any root for an even forest ("no halves, so nothing needs to be round"). **It does not work:** in an even
tree a node on a path has an even number of kids, one continues the path, and an odd number remain, so one of them is a half. Lemma 2's w is needed.
