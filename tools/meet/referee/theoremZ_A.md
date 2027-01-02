# Referee A: Theorem Z, 0 next to one very large pile ([note](../../../notes/zero_anywhere.md), sections 1 to 4 and 7)

## Verdict

**The argument holds.** I found no counterexample, no missing kernel, no failing row and no gap in section 4. The constant depends only on the starting tree. One repair is needed before a second reader writes it up, and it is about **credit**, not mathematics (repair 1). The rest is wording.

## Repairs

1. **Superdock is missing and is very close.** [Superdock](https://arxiv.org/abs/1403.1564), section 5.2:
   * his *consistent range-relaxed graceful labelling* with p on 0 is exactly the note's "set of numbers that is also the set of lengths", and his Lemma 5.4 is the step "the pile takes whatever is left";
   * his Theorem 5.9 gives one for **every tree and every node p**, so Corollary 5.10 already has the case v = p of the note's corollary (our [LITERATURE.md](../../../LITERATURE.md) says so; the note does not);
   * his Theorem 5.9 also gives the note's case **v next to p for infinitely many b**. This is my reading of his proof, not a statement of his. Glue v's branch last, scaled by m+1. In that branch p is a leaf on 0, so the largest number M is on its neighbour v. Scaling by k then puts v on 0 for every N = kM.
   * So what Theorem Z adds is: **every** large b, and exactly which trees fail. The note should say it that way. The two-leaves unit (q and g(u) − q) is in his proof as well.
2. **Corollary, v = p.** Theorem Z speaks of neighbours only, and "with the leaf rule" does not say how p follows. One line does: take v to be a leaf of the pile; a leaf on 0 forces its neighbour onto N; turn over. (Or cite Superdock 5.10.)
3. **Corollary, wording.** "Except in D(a,b) and with a path hung at its middle node" reads as if every D(a,b) failed. Say: where the middle node of D(a,b) fails the divisor rule, nothing is claimed for it or for a path hung there.
4. **Lemma 2, small gaps a reader will stumble on.**
   * The kernel step has paragraphs for T′ of class B2 and B1 and none for B3. Say: a B3 tree is a single tree, so every unit at every node is listed, and nothing needs reducing.
   * In the B1 paragraph "T′ is v – c with c a leaf, and one chain" does not fit the case where v's child has children: there the row's leaf c is the **first node of the chain**. The paragraph on the chain says this later.
5. **"y free".** "Two different linear formulas agree at most once" also needs: no new formula is identical to an old one. This is true, because every formula of a unit or of section 4 involves the newly chosen number. Worth one sentence.

## The places I was asked to attack

* **Kernel list, N odd.** Read and found complete. The three facts used check out: every unit except "two leaves" contains a node with an odd number of children; in a B1 tree every node other than v and p with children has at least two; if no two spare leaves can be taken, the branching nodes lie on one path.
* **Chain and "u free" from c.** The four "u free" rows can all be met with u < c with room (checked exactly). The numbers between c and u, and the leaf differences, can be chosen freely.
* **Help below c (t = k/2 on f′).** The set identity holds. f′ has no more children than f, its children come in twos against two of f's, their numbers are large, and the small number t clashes with nothing large. c, f or f′ with no children causes no trouble.
* **Help outside, B3, section 1 with D(a) plus a leaf, the parity argument that p on 0 with v on N is impossible in B1:** right.
* **Large and free numbers.** Every use of a unit puts it at v (number N), at a node with a large number, or at a leaf of p, whose number is free. The small numbers (t in section 4, and −1) occur only in the final labellings of bad trees, which are never used inside the induction.

## Own programs ([folder](theoremZ_check/), [run.sh](theoremZ_check/run.sh); written from the text, run before I opened `src/glue/zero_large/`)

| check | result |
|---|---|
| [rows](theoremZ_check/rowcheck.py): all 82 rows as written, every class of N mod 48, whole, distinct, inside (0,N), identity of linear forms, room; u < c for "u free" | no failure |
| [kernels](theoremZ_check/kernels.py): all 59,676 trees to 13 nodes off the pile | Lemma 1 right; every kernel is a row or a chain |
| [the theorem as a program](theoremZ_check/build_own.py), N about 10^15, each class mod 4: every tree to 12 nodes off the pile | 89,440 labellings checked; the only trees left out are the 10 two-star shapes |
| the same on 12,000 random and shaped trees (to about 100 nodes off the pile) | 45,772 labellings, no failure |
| [exact search](theoremZ_check/exact.cpp), no knowledge of the proof: all trees but two stars, 9 nodes off the pile, 17 to 20 leaves | all found |
| same, 10 nodes, 19 and 22 leaves, stopped on time | at least 1,000 cases, none missing |

Twelve rows are never reached by the program (they are not kernels, or another row or unit comes first); the row check covers them. The writer's [run.sh](../../../src/glue/zero_large/run.sh) was run afterwards and reports no problem in its rows or builds, and D(a,b) as the only failing shape in its exact search.

**Machine-only:** nothing in the theorem. The rows can each be checked by hand. The exact-search *Observation* in "Answer first" is machine-only, as it says.

## Prior work (about twenty minutes)

* Superdock, arXiv:1403.1564: **read passages** (Lemma 5.4, section 5.2.3, end of the proof of the theorem before it; his account of Van Bussel, Definition 2.53 to Theorem 2.57). See repair 1.
* Letzter, Pokrovskiy, Williams, arXiv:2511.11331: **abstract** only; about another question.
* Van Bussel 2004 and Dumas: **not read by me**; the note's account of Dumas Theorem 8.1 rests on [our earlier reading](../../../notes/papers_read_7.md).
* Two web searches on 0-rotatable trees with many leaves showed no statement of "every large b, v next to the pile". This is a short search, not a survey.
