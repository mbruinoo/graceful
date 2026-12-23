# Where the clean proofs in [note.md](note.md) differ from the old text

For correcting README §39, §41 and the write-ups [`src/e2e`](../../src/e2e/WRITEUP.md), [`src/slots`](../../src/slots/WRITEUP.md), [`src/deg3`](../../src/deg3/WRITEUP.md). README and INTUITION.md were not edited.

**Later the same day.** This list describes the first version of the note. Since then: the wider Theorem J and Corollary V are machine-checked in Lean (ledger rows 209, 218); Lemma 6 and Propositions 5 and 7 are Proved (row 219); Kotzig 1973 has been read, and neither Theorem J nor Corollary V is in it (row 221). Where §1, §4 and §5 below say otherwise, the note is right.

**Letters.** After the cold read ([report](../../tools/meet/referee/note_cold.md)) some letters in the note changed: B(v) is now Bal(v), the root b of X is v, and the root r of the 19-vertex tree is v. This list keeps the old ones.

**Applied 23 Dec 2026 by the cleanup session** to README, LITERATURE.md, `src/e2e`, `src/slots`, with the later status of ledger rows 217 to 219 where it differs from this list.

**Outcome.** Every proof went through. No theorem was found false. Two theorems have a wider form than we stated, one long case proof became short, and several sentences around the theorems are wrong or out of date.

## 1. Stronger than before (Argued: one writer, needs a reader)

| Item | Old | Now |
|---|---|---|
| Theorem J | X and C both full, near(C) ≤ far(X) ≤ far(C) | X full, near(C) ≤ far(X), and D(c) contains only 0, …, far(X)−1. C need not be full. The proof is unchanged. Last step for 836 instead of 810 of the 25,049 full rooted trees on 14 vertices |
| Corollary V, last branch | t_m or \|C_m\|−1−t_m in the slot set of the last branch | the last branch needs only a *graceful* labelling with its root on label t_m; no gap in it. The step is Chen–Lu–Yeh Theorem 1, and the "keep" half of [`src/two`](../../src/two/WRITEUP.md) §2 already uses it; new here are only its place in the corollary and the count. At 12 vertices it covers 4,407 of 4,766 pairs instead of 3,567 (4,757 are possible) |
| "Balance has a solution = no parity property" (maximum degree 3) | case analysis over kinds of classes, `slots_B` Part 3 (a) | short proof by neighbouring exchanges: [question_621.md](question_621.md) |

The second row bears on the builder: `src/two` states the rule with any graceful line but, by its §4, feeds it slot sets. A table of graceful root labels for small last branches would reach more.

## 2. Simplifications

* **Definition by sums.** With positions counted from the outer end in both classes, an α-labelling is a pair of bijections whose sums over the edges are 0, …, n−2. The special convention for the gap of a single vertex (both `e2e` referees asked for one) is then not needed.
* **Joining rule.** Its proof is one line: the edge bc has sum |X|−1, the one value missing.
* **Second half of the two-line rule** follows from the symmetry of the depth set (referee e2e_B). The write-up's change of roles is dropped.
* **Sharpness of Theorem J.** Both smallest failures are the path on 5 vertices. Both follow by hand from the balance identity (its middle vertex always has position 1). Before, they were search results.
* **The Conjecture without "tails" and "stems".** D(v) = B(v), except that a leaf may miss its two end positions; Lemma 4 says exactly when. This is equivalent to the README form.
* **The 19-vertex tree.** The note prints labellings for positions 0, 4, 6, so the whole depth set is now checkable by hand. Before, the positions that do occur rested on a program.

## 3. Gaps closed in the write-ups

* `src/slots` Lemma 4 (wide node): "k more arcs may use the sums left free" was asserted. The note counts the edges first: exactly r small, a−1−r large, k middle. It also treats the case r < k₁ and names Cauchy–Schwarz (referees slots_A §6b, slots_B Part 3).
* End lemma: needs "k smaller than the size of the class" (three_C). Included. It **Fails** without it for stars.
* `slots_B` Part 3 (a): the case of two classes with only odd degrees was missing (three_C). Included: there V ≡ −(a−1)(b−1), which is even.
* `src/slots` Lemma 2: "c is on the last slot" means c has position 0 in its own class.

## 4. Sentences to correct

| Where | Problem | Correct |
|---|---|---|
| `src/slots` opening item 1, §3 row H(D), "Status" line | says "on 19 or more nodes" | **Fails** at 19; see README §41 |
| `src/slots`, first bullet under Lemma 1 | Rosa's parity condition "is contained in it" | false as argued. Modulo 2 the identity is Theorem 1.1 of Brinkmann et al.; Rosa's condition is for graphs with all degrees even |
| `src/slots` §6, diameter 4 | "I believe this is known" | Classical: stated by Rosa 1967 (Theorems 2, 3), proved in Huang–Kotzig–Rosa 1982, Theorem 4.1 |
| `src/slots` §8 | Brinkmann et al. "not read" | read, ledger row 184 |
| `src/e2e` item 4 | "gluing can never reach them" | false, 9 vertices (e2e_A §6) |
| `src/e2e` §4 | 17- and 19-node branches: "about half the slots exist" | false: both are full (e2e_A) |
| `src/e2e` item 3, §5 | "would settle 23 of the 27" | only if the last two branches are no exception and the others are full (e2e_A §5) |
| `src/e2e` §7 | nothing found on the set of slots | it is Kotzig's depth set, 1973 |
| `src/e2e`, `src/slots` status lines | "argued, not refereed" | the results are in README as Proved |
| README §41, 19-node argument | "one writer, not refereed" | one referee (three_C, row 195), and rewritten and checked here. Under the rule of 23 Dec 2026 this meets **Proved**, if the helm accepts this note as reader B |
| README §41, "balance = parity property" | "one reader" | same remark for the old proof (writer slots_B, referee three_C); the new proof has one writer |
| README §39, Corollary V | "each needed slot t_i lies in the slot set of C_i" | true, but the last branch has the weaker condition above |
| [LITERATURE.md](../../LITERATURE.md) | Rosa 1967 "not opened"; no rows for Brinkmann et al., Shiue–Lu, Rosa–Širáň, Chen–Lu–Yeh, Kotzig 1984 | rows 181, 184, 187, 189, 190, 197, 204 of the ledger |

## 5. What was checked, and what was not

* **Checked at the source:** Superdock, arXiv:1403.1564: Definition 2.6 is the depth set with the credit to Kotzig; Theorems 2.33, 2.34 (joining at a common vertex on 0), 2.76, 2.77. His Theorem 2.8 (quoting Cattell) gives, for the centre of the path with 4 edges, everything except 0. The truth is {1}: position 2 is missing too.
* **Not opened by me:** Brinkmann et al. (host blocked), Koh–Tan–Rogers, Chen–Lu–Yeh, Shiue–Lu, Rosa 1967. What the note says of them rests on `notes/papers_read_5.md` and ledger rows 181, 184, 189, 190. In particular the wording of the parity property, "Question 6.2.1", and equation (3) of Shiue–Lu were not compared with the originals.
* **Huang–Kotzig–Rosa 1982** was read while this note was being written (ledger row 204); the note uses that reading. Item 5 of the brief is therefore a statement now, not a question.
* **Not opened by anyone here:** Kotzig 1973, the source of the depth set. README §39 says the list of likely papers is ended; this one should be added to it as open.
* **Computed afresh** by [`check/depth.cpp`](check/depth.cpp), which shares no code with the earlier programs: full and empty depth sets to 14 vertices, 810, 2,389, 3,567 and 4,757, all equal to the referees' numbers; the 298, 0, 672, 1645 labellings of the 19-vertex tree equal those of three_C.
* **Re-run, not rewritten:** the table at 16 to 21 vertices. The program of slots_B gives the same numbers again at 16 to 20, that of slots_A at 16 to 21.
* The crowd family (Lemma 3 of `src/slots`), used in one sentence of §4, is cited and not rewritten.
