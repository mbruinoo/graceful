# Cold read of notes/note_root_positions/note.md

*23 December 2026. Parts 1 to 3 were written after reading the note once, start to finish, and before opening any other file in the repository or running anything. Line numbers are those of the note at commit 56bc1ea.*

## 1. What the note claims, in my own two sentences

If you know which places in its colour class the root of a tree can occupy over all α-labellings, then hanging one tree on the root of another is easy arithmetic on those sets, which gives a condition for "every place occurs" to survive the hanging, and a condition for a vertex with many branches to get label 0. In the other direction a weighted balance identity (weight degree minus 1) restricts those places, and for maximum degree 3 the note reports by computer that balance is the only restriction apart from one local obstruction at leaves and finitely many small trees, conjectures this for all large trees, and shows that this would settle a question of Brinkmann et al. from some size on.

## 2. Where I had to stop

**Undefined, or used before it is introduced**

1. L5, L7: "We prove three things", but the third item is a computation and a conjecture. Only the first two are proved. This is the first sentence a specialist checks, and it is the only real overclaim I found.
2. L7: "size conditions" and "Theorem J" with no condition given. The condition is one line and could be stated here.
3. L8: "the non-leaves balance about the middles" leaves out the weight deg − 1. As worded it suggests an unweighted balance.
4. L9: "an exception", "of its kind": exception to what is not said until §4 (D(v) = B(v), with one allowed kind of failure at leaves).
5. L17 against L23: f is the labelling, and four lines later f is the size of a class. In the joining rule, f and f′ are sizes again.
6. L25: the "depth set" is defined as a set of positions, not depths. The next paragraph shows that the two agree, but the definition comes before the reason.
7. L23, L84: "x" is a vertex in "an edge xy" and a function in x(v).
8. L90 and L59: m is the number of branches, then the size of the odd class. L131: a and d are vertices, after a was a class size and d a depth. L115: B is a class and B(v) a set.
9. Names: Theorem J, Corollary V, Corollary 1, Proposition 2. The letters mean nothing to an outsider, and Corollary V does not follow from Theorem J; it follows from the joining rule.
10. L11: the list of status words omits "Conjecture" and "Fails", both used later in bold or as headings.
11. L182: [S] has no title, though it is the source given for the central definition.
12. No author is named, and "reader" is not explained (L11, L13, L157, L190: "two independent readers", "one referee", "several readers"). A specialist will ask who or what the readers are, since the status "Proved" is defined through them.

**Steps I could not follow, or could not check from the note**

13. L70–74: Cattell's Theorem 2 is corrected but never stated. "The list" in "with both corrections the list is right" is not in the note. The reader can check D = {1} and D = {0, 2, 4}, but not that the printed theorem says otherwise. Two lines quoting it would fix this.
14. L76: "Theorem J gives the last step for 836 of these". I read: there is a branch C at v such that (X, v) and C satisfy the hypotheses. It should be said.
15. L76: "the exact label sets", "the form with depth sets only", "the form with full branches": three versions of Corollary V not matched to named conditions. Whether the branches may be ordered freely is not said either.
16. L86: "So it is not sufficient" does not follow from the sentence before it. A smallest example would do.
17. L149: "exactly when Lemma 4 says so" makes the statement depend on D_{T−v}(c). The conjecture is precise only after unpacking.
18. L151, L155, L157: the proofs of the family in L, Proposition 7 and Corollary 8 are in other files. The sketch in L159 does not explain why n ≥ 8 is needed, nor what happens when v is a leaf and balance allows only the end positions.
19. L111: "one of three": three vertices, I assume, by parallel with "legs of two vertices"; but L91 counts legs in edges.

**Unclear status**

20. L49, L59: "Argued and machine-checked", next to an argument of two lines that anybody can check. A specialist does not know what is being withheld. (See part 6 for the ruling.)
21. L129: "exhaustive at each size, by two independent programs", but footnote 3 says that at 21 vertices one of the two ran a sample and a solver finished. The sentence should carry the footnote's qualification.
22. L121: "All other exceptions seem to die out" carries no status word; it is the table plus the conjecture.
23. L55–57, L111 (k = 0, "exactly when it is a caterpillar"): fine, but the mix of Classical and [L] in one sentence took two readings.

**Overclaims of novelty or correctness**

None apart from item 1. The novelty remarks (L94, L111, L165) are careful. L151 ("was a guess of ours … and it **Fails**") is notebook history that an outside reader does not need.

## 3. Are the main statements precise enough to attack?

Yes. The joining rule, Corollary 1, Theorem J, Corollary V, Proposition 2, Proposition 3, Lemma 4, Lemma 6, Proposition 5 and Proposition 7 can each be programmed directly from the wording. The Conjecture can be programmed too, once "exactly when Lemma 4 says so" is read as: D(v) = B(v), or v is a leaf, 0 ∉ D_{T−v}(c), and D(v) = B(v) without 0 and f − 1. Two things are not attackable from the note: the claim about what Cattell printed (item 13), and the four counts in L76 until items 14 and 15 are settled.

By hand I checked every proof in the note: joining rule (a) and (b), Corollary 1, Theorem J, Corollary V, the nine-vertex path, Proposition 2, the parity derivation, the five-legged spider, Proposition 3 with both cases r ≥ k₁ and r < k₁, "p ≥ 6" in L111, Lemma 4, Lemma 6 and Proposition 5. I found no gap.

---

*Parts 4 to 7 were written afterwards, with programs of my own ([`work_note_cold`](work_note_cold)) written from the note's wording, and then the ledger.*

## 4. Trying to break it

Nothing in the note is false in any case I tested. The three statements I trusted least were the counts in the Reach paragraph, Proposition 3 (the bound for k > 0), and the maximum-degree-3 package (table, Proposition 7, Proposition 5). The enumeration gave the others almost for free.

| Statement | Test | Result |
|---|---|---|
| Reach counts | all rooted trees to 14 vertices, graceful labellings to 12 ([`cold.cpp`](work_note_cold/cold.cpp)) | 32,973; 25,049; 836; 810; 4,766; 4,757; 4,407; 3,567; 2,389: all nine reproduced |
| Theorem J, Corollary 1, Lemma 4, reversal | every rooted tree to 14 vertices, every branch at the root | 0 failures |
| Corollary V, both conclusions | every rooted tree to 12 vertices, every order of the branches | 0 failures |
| Propositions 2 and 3, Lemma 6 | all 602,057 α-labellings, 2 to 14 vertices, every vertex | 0 failures; the total matches footnote 2 |
| Parity property gives no α-labelling | all trees to 14 vertices, any degree | 0 failures |
| Proposition 7 | every tree of maximum degree 3 on 4, 8, 10 and 12 to 17 vertices ([`deg3.cpp`](work_note_cold/deg3.cpp)) | 0 failures |
| D(v) ⊆ B(v), and the table | same trees | 16: 24,631 / 41 / 34. 17: 56,011 / 41 / 10. Both columns reproduced; 18 to 21 not run |
| Question 6.2.1 | same trees | "no α-labelling exactly when parity property" fails at 8, 10, 12 and holds at 13 to 17 |
| Proposition 5 | the printed tree and labellings ([`nineteen.py`](work_note_cold/nineteen.py)); full count without the balance identity ([`nineteen.cpp`](work_note_cold/nineteen.cpp)) | the three edge lists are α-labellings of the right rooted tree; 298, 0, 672, 1645, 672, 0, 298 at the even positions, none at the odd ones |
| The family in L (after the Conjecture) | L = 1 to 9 | exactly the two end positions |
| p legs of two vertices, one of three | p = 1 to 5 | α-labelling for p = 1, 2, none for p = 3, 4, 5, as the note says |

**The two corrections to Cattell, Theorem 2** ([`paths17.cpp`](work_note_cold/paths17.cpp), every vertex of every path to 17 vertices). Vertices that are not full, up to symmetry: the end of the paths on 5, 9, 13, 17 vertices (missing 1, 2, 3, 4); the vertex next to the end on 6 (missing 1); the centre on 5 (missing 0 and 2); the centre on 9 (missing 1 and 3). So D = {1} and D = {0, 2, 4} as claimed. Against the printed exception list as ledger rows 206, 208 and 218 give it (end of 4s+1; centre of 5 missing only 0; next to the end of 6), these are the only two differences. I did not see the paper itself.

## 5. Statuses against the ledger

They all match: Corollary 1, Propositions 2, 3, 5 and 7, Lemmas 4 and 6, the family in L, Corollary 8, the table (rows 183, 185, 186, 195, 205, 209, 218, 219, 222). The one difference was the wider Theorem J and Corollary V, "Argued" in the note and **Proved** by the ruling in row 222. **I made that two-line edit; it is the only change to the note.**

## 6. For the writer

*Consequences of the edit*

1. L11 defines **Proved** as "passed by two independent readers". Row 222 gives Theorem J and Corollary V the word on another basis (machine-checked proof, statement compared by a reader, separate test programs). The definition needs that second route.
2. L68, 'Condition (ii) contains the "Proved" form', now refers to words that are gone. Say: contains the form with depth sets, "t_m or |C_m|−1−t_m lies in D(c_m)".

*Most worth doing, in order*

3. L5 "We prove three things": two theorems and a conjecture with evidence (stop 1).
4. State Cattell's Theorem 2 as printed, in one sentence with its three exceptions (stop 13). The sentence is in ledger row 206.
5. Say who the readers are, and put an author on the note (stop 12).
6. L76: define "gives the last step": some branch C at v and the rest X satisfy the hypotheses. That reading reproduces 836 and 810. Say that branches may be taken in any order. "The form with depth sets only" (3,567) is the one with t_m or |C_m|−1−t_m in D(c_m); reading it as t_m ∈ D(c_m), the note's own α-condition, gives 3,361, so a reader who recounts from the text will get a different number (stop 15).
7. L129: carry footnote 3's qualification for 21 vertices (stop 21).
8. Corollary 8: say in half a sentence that n ≥ 8 serves the case where all degrees are 1 or 3 (more than four leaves, so one is off the end positions). I found this only in `question_621.md` (stop 18).
9. One letter per object: f, m, a, d, x, B (stops 5, 7, 8). A title for [S] (stop 11). "Weighted" in L8 (stop 3).
10. The family in L is Proved by both slots referees, but the file the note links still lists it as "argued, not refereed" in its opening. Link a referee report as well.

## 7. Would I keep reading after page one?

Yes. The question is natural, D(v) is Kotzig's own object, and the first page gives both a positive and a negative result with proofs of a few lines. The five-vertex path showing that both conditions of Theorem J are needed convinced me that the author knows the ground. What nearly stopped me was the opening: "we prove three things" where the third is a conjecture, results named by letters without their hypotheses, and a definition of "Proved" that rests on unidentified readers.
