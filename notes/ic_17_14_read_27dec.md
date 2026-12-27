# The report IC-17-14, read (27 December 2026)

**Result.** The report proves nothing that Luiz's thesis (2018) does not, and nothing in it contradicts or contains
Theorem 1 or Corollaries 1.1 and 1.2 of [the note](note_placement/note.md) (subcubic lobsters). It leaves open exactly
what the note settles: two forbidden endings, Y-legs, and an unbalanced contree (Section 5, Figure 12 of the report).
The one change the note needs is credit: results it gives to the thesis alone were published earlier by **Luiz,
Campos and Richter**. The 2019 journal article is still unseen; the report (2017) is not proof of what the article says.

**The file.** A. G. Luiz, C. N. Campos, R. Bruce Richter, *On α-labellings of lobsters and trees with a perfect
matching*, Technical Report IC-17-14, Institute of Computing, Unicamp, 14 August 2017; cover plus 15 pages (16 PDF
pages; SHA-256 `7dfea3b45a2ec710036fd4234fb4e98c10d2517fa407733b438a078b86c95656`). Transcribed by one AI reader and
checked by a second, who typed the numbered statements blind and found no transcription error. The verified copy is in the
author's readable folder. No person has proofread it.

## 1. Statement by statement

| Report | Thesis | Against README §43.3 and [luiz_questions](proofs/luiz_questions_27dec.md) |
|---|---|---|
| Conjecture 1 (Brankovic and others): largest degree 3 + perfect matching gives α | Conj. 4.2 | the note's Cor. 1.2 answers it for lobsters |
| Question 2 (Brinkmann and others) | Question 4.3 | the note's Cor. 1.3 answers it for lobsters |
| Theorem 3: lobster, largest degree 3, no Y-leg, at most one forbidden ending, gives α | Thm 4.4 | contained in Theorem 1 |
| Theorem 4: perfect matching, contree balanced with α, gives α (any degree) | Thm 4.5 | not contained (not only lobsters); no conflict |
| Corollaries 5, 6: balanced caterpillar contree; lobsters with such a contree | Thm 4.6, Cor. 4.7 | Cor. 6 is for any degree; Theorem 1 covers degree at most 3 only |
| Lemma 7 (Kotzig): joining | Lemma 4.8 | the note's Lemma 1 (a) |
| Lemmas 8 to 11: blocks | Lemmas 4.9 to 4.12 | see Section 2 |
| Proposition 12; Theorem 13 (Broersma and Hoede) | §2.5 | as known |
| Theorem 14: strongly-α exactly when the contree is balanced with α | Thm 4.13 | the note's doubling paragraph |

Questions 7.2 and 7.3 are **not** in the report; they are the thesis's.

**Differences from the thesis.** (i) The report states Lemma 9 (fourteen infinite families) with no proof; the thesis
proves it (Lemma 4.10, figures and induction). (ii) Family (∅,1): the report excludes 5 and 8 nodes, the thesis's
item (viii) asks at least 6 and not 8; same set. (iii) The report's definition of d^← and d^→ (p. 4) is the reverse
of what its examples and Figures 2, 4(b), 6 and 8 use. Harmless if one convention is kept (mirroring swaps them).
Smaller slips: "|V(T_1)| = 9" for T′_1 (p. 9); "s_ℓ" for s_ℓ1 (p. 10).

**Checks by program** ([check.py](proofs/check_ic1714/check.py); CP-SAT).
* Lemma 9, all members with at most 34 nodes: every one has the promised labelling; the sizes it excludes are
  impossible (5, 8; 12; 7, 11; 10, the last three lying inside or at the edge of its stated bounds). Lemma 10: all six.
* Theorem 14 against complete search, all 253 trees with a perfect matching and 2 to 14 nodes: no mismatch.
* The labellings printed in Figures 2, 10, 11 and 12 are graceful and α. The Figure 9 tree (8 nodes, one node of degree
  4) has no α-labelling at all. So the bound "degree at most 3" in Corollary 1.2 cannot be dropped (also Huang,
  Kotzig and Rosa 1982: diameter four).

## 2. Placing a chosen node on a chosen number

No statement of the report does this for a lobster. Two things come near.
* **Lemma 9** places two chosen spine nodes of certain caterpillars (v₃ and v_(n−b)) at opposite extremes of their
  sides at once. These caterpillars have long bare stretches, which our caterpillar theorems (no three marked nodes
  in a row) do not reach. Lemma 10 places v₃ alone.
* **Inside Theorem 3's proof** (not stated there): the blocks are stacked with the left end of each on an extreme
  place, so the first node s₁ of the longest path, at the end that may be forbidden, ends up extreme. Turned over,
  it gets the number 0. So their construction, read this way, puts a chosen end of the longest path on 0 for every
  subcubic lobster with no Y-leg and at most one forbidding ending, **bare stretches included**, where Theorem 4 of
  the note (no 000) does not speak.

**My own check of that reading (Observation).** All words over {0, L, P} with at most 8 inner letters and at most 22
nodes whose far end is not forbidden (7,173 words): some α-labelling has the near end on an extreme place, no
exception. It does not contradict the note's exceptions. It is not a theorem of ours: I did not referee their
induction (Lemmas 4.10 and 4.12).

[lobster_every_node](proofs/lobster_every_node_27dec.md) (inner nodes away from the extremes) is not touched.

## 3. Sentences of note.md that must change (made by the deputy, 27 Dec, ledger row 347; the optional one skipped)

All are attribution. Section names as in the note.
1. §1.3, *Lobsters of maximum degree 3*: "Luiz (thesis 2018, Theorem 4.4) gives ... and settles the perfect-matching
   case when the contree is balanced (Corollary 4.7; see also Luiz, Campos and Richter 2019)." Both results are Luiz,
   Campos and Richter (report 2017, Theorem 3 and Corollary 6; thesis Theorem 4.4, Corollary 4.7).
2. §1.3, *Joining*: "Luiz 2018, Theorem 4.13, shows that this keeps α." Add: Luiz, Campos and Richter 2017, Theorem 14.
3. §3.1, last paragraph: "... (Theorem 4.4) are Luiz's" becomes Luiz, Campos and Richter's.
4. §6, *Doubling*: "that doubling keeps α on a balanced contree ... are Luiz's (2018, pp. 67–68 and Theorem 4.13)".
   The α part is also Theorem 14 of the report, by all three.

**Optional.** In §1.3 *Caterpillars*, a sentence on Lemma 9 placing two spine nodes. "To our knowledge, these two
answers have not appeared before for every size" (§1) may stand; the report does not answer them.

**Also stale, outside the note:** README §43.3 and §43.4 still say the 2019 paper's content is unread beyond the
abstract (true of the article; the report is now read), and README §43.3 gives Theorem 4.4 and Corollary 4.7 to
"Luiz's" alone.
