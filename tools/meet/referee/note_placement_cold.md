# Cold read of the short note on placement (27 December 2026)

**Verdict: ready to freeze, with the corrections listed in §2 (all made), once the author has decided the points of §4. For arXiv, the files of §5 must be deposited first.** No theorem statement contradicts its proof file. One hypothesis was unreadable as printed (what an "inner letter" is in the Corollary of §4.1), one sentence of the definitions was wrong for general trees, and one Observation was out of date.

Read: [`note.md`](../../../notes/note_placement/note.md) at commit 4479a7db, first and alone; then the brief, [`RESULTS.md`](../../../notes/note_placement/RESULTS.md), the statements and the relevant sections of the eleven proof files, README §42 to §44. The proofs were not refereed again. The reader is an AI model.

## 1. First reading, before opening anything else

* **What it says.** In an α-labelling of a caterpillar of maximum degree 3, a chosen vertex can sit at any position of its colour class (Theorems 1, 2); in a lobster the two spine ends can be placed together (3, 4); all lobsters of maximum degree 3 but a short list have α (5); so such trees can be joined by any edge to any graceful tree that is not too large (6).
* **Would I believe it?** Lemma 1, Lemma 3, the size bounds in Theorem 6 (|B| ≤ 2s, 54 vertices, (3N+2)/5) and the exceptions in Theorem 5 (vertex counts, parity of the family) I checked by hand while reading: right. Theorems 1 to 5 rest on programs. I would believe them as far as I could rerun them; the note does say which programs.
* **Where I stopped.** (a) "Modulo 2 only the vertices of degree 2 remain": false in a general tree. (b) "Excluded" could not be applied: it did not say which vertices count as known. (c) "Inner letters" in the Corollary of §4.1: §2.4 suggests "not an end letter". (d) "All spine vertices of degree 2 in one class": spine ends included or not? (e) "One tree per size" for Chung and Hwang: those trees have 2k + 2 vertices, so even sizes only. (f) "Bare" and "evenly leafed" were not defined. (g) The repository for maximum degree 4 had no link.

## 2. Changed in the note

| Place | Change | Source |
|---|---|---|
| Abstract | "inner" spine vertices; the bound 16 stated; 108 words | proof of Theorem 1 |
| §1 | *bare* defined; an unused phrase removed | |
| §1.1 | the exceptional vertex takes no odd place: Classical, Anick 2016, Theorem 3 (reference added) | [allcat_A](allcat_A.md) |
| §1.3 | Chung and Hwang: one tree for each *even* number of vertices | count of vertices |
| §1.3 | Krop's proof: says what is wrong (Proposition 2.5 is false as printed) with an example on 5 vertices, checked here | [literature](../../../notes/literature_inner_25dec.md) §13.2 |
| §1.3 | the degree-4 repository linked; Younso's second preprint (every large tree graceful, not peer reviewed) added. It would contain the graceful part of our statements for large trees and was missing | `LITERATURE.md` |
| §2.3 | "even degree" for "degree 2"; *known* and *excluded* defined in full | [D's file](../../../notes/proofs/lobster_deg3_27dec.md) §2 |
| §2.2 | which parts of Lemma 1 are in Lean: (a) and (b) | earlier note |
| §3 | "marked vertices in one class"; the evenly leafed class defined | README §42 |
| §3, §7 | Observation: complete tables to **31** vertices, by two programs, runs of bare vertices allowed (the note said 24) | ledger row 281 |
| §4.1 | Corollary: *inner letter* defined (three letters before and three after) | D's file, §0 |
| §6 | doubling credited to Broersma and Hoede as well as Luiz | [new_trees_B](../../../notes/proofs/new_trees_B_26dec.md) §9 |
| §8 | commands for Theorem 1 as printed did not run (`build` missing; `small2.sh` needs its folder and two sizes); what the check for letters 0123 covers; the table of files to deposit | the scripts |

**Elsewhere.** `RESULTS.md`: a table of names (note, proof file, README), Statement N two programs, the step of D two programs, the command for U₂. `lobster_deg3_27dec.md` §10: the argument for 22 written in. `aprime_24dec.md` §8: a helm note, since the file still said **Conjecture**. README §42: "14 and 16" is now "16"; "tables only to 24" is now 31.

## 3. The writer's doubts

The ledger row names five of the nine; I had no list of the other four, so they are not answered as such.

| Doubt | Answer |
|---|---|
| Statement N's base: one program or two | **Two.** Reader B's `ends.cpp` and `walk` (18 to 94), and referee A's `nbase.cpp`, written without opening them ([base_A](base_A.md) §8) |
| 14 or 16 in README §42 | **16.** The one-ahead theorem is stated and proved from 16; at 15 one place is impossible (0101100110). The class with all marked vertices in one class starts at 15 and fails at 14. No source for "14" |
| 22 or 26 | **22.** I checked the referee's argument: a piece rules out one value of d, or {2, 3} if it is 313101313 asked for 2 or 3; so one of 1, 2, 3, 4 is left. 3131313 has only the inner letter 1 and is no piece |
| Private store | §5 |
| Reference data from our notes, not from the papers | still so; see §4 |

**Is Theorem 5 rightly credited to Luiz?** This is Theorem 5 of the joining file (doubling), not of the note. Yes: the formula is on pp. 67–68 of the thesis and "α is kept" is Theorem 4.13; the operation is Broersma and Hoede's. Ours are the range of places, the seeds and the last clause.

## 4. For the author

1. **The author line and the statement of how the note was made** are open.
2. **The remark on Krop's paper** says in public that a printed proposition is false. It is right (5 vertices), but it is the author's decision; "graceful for an almost perfect matching: Krop 2014" alone would also do.
3. **Luiz, Campos and Richter 2019 is unread** and may contain part of Theorem 5. It should be read before arXiv. Panigrahi and Mishra 2009 likewise for §6.
4. **The remark on Luiz's Questions 7.2 and 7.3 is a Conjecture** only because the translation had one writer and one referee. A second reader would settle it.
5. **References** come from our notes. Volumes and pages need one check against the papers. The entry for Luiz, Campos and Richter 2020 has no title.
6. **Order.** It serves: joining rule, caterpillars, lobster ends, existence, joining. Two costs for a reader: Theorems 3 and 4 are stated in §1.1 before the word notation of §2.4, and "spine" means two things (§2.4 and §5), which the note says. The status words inside theorem headings are unusual in a paper; I left them, as the rules of this repository ask for them.

No new proof is needed for anything the note states.

## 5. What an outside reader cannot rerun

Without `SCRATCH_URL` five checks stop at once (tried here: letters 012, letters 0123, long tails, both forms of Theorem 4). Files to deposit: two for letters 012, two for letters 0123, three for the tails, one for 23 places, one for 1,000 places; the names are in §8 of the note. Four of the nine cannot be made by the check itself: `deg3/certificate.gz`, `deg3/readerB_labels.gz`, `lob_tails_refA_blocks.gz`, `lob_tails_refA_blocks59.gz`. Theorems 1, 2, A, B, 5 and 6 need nothing from the store.

The check for letters 0123 does **not** compute the base at 22 to 40 vertices; that is in the first writer's and referee A's programs, which take hours.

## 6. Run here

| Check | Result |
|---|---|
| Theorem 5: `check.py`, `five.py` | all checks passed |
| Theorem 6: `check_new_trees/run.sh` | nothing wrong, nothing missing |
| Theorem 3, letters 012 (96 s) | ALL SHOWN, 0 open: 83,466,258 pairs, 1,424 excluded; 276 cases, 1,096,214 branches |
| Theorem 4 at 23 and 17 (30 s); at 1,000 (20 s) | ALL SHOWN, 0 failures, both |
| Long tails (59 s) | 119,549 of 119,552 pairs at 73 to 80 vertices by a block, the other 3 by a cut (as stated); 764,730 stored labellings for smaller sizes read, 0 wrong, 0 missing; 0 of 258,469 pairs at 44 to 54 without a cut |
| Theorem 3, letters 0123 (about 8 minutes) | step 215,348,272 readings, 0 open; base 41 to 53, 0 open; exactly the three listed pairs impossible |
| `small2.sh` at 16 to 18 | only the parity exception missing |

The five lobster checks used the store, read only.

Not run: the checks of Theorems 1, 2, A and B (tens of minutes to hours). Every number of four or more digits in the note was searched for in the sources: all found there; for the smaller numbers in the theorem statements I compared by eye.
