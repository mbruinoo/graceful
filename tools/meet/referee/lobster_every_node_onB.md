# Referee on reader B: inner nodes of lobsters (28 Dec 2026)

**Verdict: stands with repairs. The repairs are wording; no statement changes.** I found no gap in the hand arguments of §2, §3, §4, §6, §7 and §8 of [`lobster_every_node_B_27dec.md`](../../../notes/proofs/lobster_every_node_B_27dec.md), and no counterexample by program. Theorem 1 (50, 59), Theorem 2 (920, 1,455), Proposition 3, the two-bad-cuts form of the Cut lemma and the joint sizes 356 and 533 can be counted as read by a second reader. Statement D was used, not re-checked. Status words are the helm's.

| item of the brief | verdict |
|---|---|
| 1. §2, §3, Cut lemma with at most two bad cuts, no condition u ≥ 4 | **stands** |
| 2. §4, Theorem 1, 50 nodes a side, t from 59 | **stands** |
| 3. §6, Theorem 2, 920 and 1,455, rows b, a, G | **stands with repairs** (two words in §6) |
| 3. "the writer's version did not always meet u ≥ 4" | **true** (details below) |
| 4. §7, Proposition 3, and §8, sizes 356 and 533 | **stands** |
| 5. whole labellings | **done**: Theorem 1 more than 1,200, Theorem 2 224 (row a 109, b 65, G 50); none failed |

## Repairs, made in B's file

1. §3, *Tests*: "about 170,000 long sides" → "about 111,000" (the number in §9 and in the run).
2. §6: "where X1 X2 = X̂ and M Y is what B leaves of Ŷ" → "where X1 X2 and M Y are what B leaves of X̂ and of Ŷ". B takes letters from both parts; the formulas (X̂_R − ρ_X = nodes of X1) read X̂ as the whole left part.
3. §6, *The part left out*: "at least three letters beyond these h" → "at least four". The Cut lemma needs k ≥ h + 4. The bound holds: at least 14 nodes lie beyond the h letters, and a letter has at most 4.

Noted, not edited: in §4, "M_R ≥ t − 18 ≥ 41" is for t ≥ 59; at the sharper bound 3m + 47 it is M_R ≥ 35, still enough. The Cut lemma does not ask M to have 26 nodes; it need not, because k ≥ h + 4 already gives M three middle letters.

## By hand

* **§2.** Rules 1 and 3 and the two-kind argument for Rule 2 are complete. *Free outer ends* is right for a whole side, with and without v̂.
* **§3.** (U) holds in both directions (a later cut of the same parity turns at the joint, an earlier one is not tied). The step k ≤ K − 3 holds, also when the overlap is the single letter K − 1: a kind II middle would then continue through K, against the choice of K. Last paragraph: K − 2 bad makes Y there tied, so a second cut k′ is earlier, its middle holds K − 1 and K, and K does not break the pattern. K = e leaves two letters after K − 2 and K = h + 2 puts K − 2 below h + 4: neither is a cut. So the two bad cuts depend only on the word (K, k′), not on where M begins or on the places asked. This is what §6 needs, since B and the right cut change with κ.
* **§4.** Tool A and Tool B, both cut equations, the pairs, and every size. t ≥ 3(m + 14) + 5 is exactly M's need; Y's need d + (X̂v̂)_O ≤ Y_R − 2 is met with nothing to spare. Three cuts in the 12 integers: M_R grows by 1 to 4, starts at most 1 and ends at least t − m − 2.
* **§6.** The twelve cut equations of the table against the Stacking Lemma, the levels, the three rows at their limits, h ≤ 23, and that no choice is circular (the value picked at one cut does not change what is asked at the other). Exactly tight in row a: X1 (23 against 23), Y at X̂_O = N + 222, and M (577 nodes a side against 577). Any change to Lemma W's windows touches these.
* **§7, §8.** The count gives Proposition 3 at once. R ≥ (n − 1)/3 gives 356 and 533; both corollaries' ranges are right. The word 0 (31)^23 0 1^25 0 has 191 nodes, R = 119, and is the smallest of the form 0 (31)^a 0 1^b 0 inside the hypotheses.

## The writer's row a (brief, item 3)

In row a the number u of the Cut lemma is B_q, the nodes of the short piece B on v's colour. The writer's Cut lemma asks u ≥ 4 and the writer's Lemma W promises nothing about B_q. Of the 519 type-0 labellings in [`lemmaW.txt`](../../../notes/proofs/check_lobster_every/lemmaW.txt), 95 have B_q ≤ 3 (count command added by the deputy: `python3 tools/meet/referee/work_lobster_every_onB/bq.py`). **Smallest case:** v a leaf, B its letter alone (2 nodes), B_q = 1, κ = 0. Cutting the list to B_q ≥ 4 (even ≥ 2) leaves it open for v a leaf with 001001… read outward on both sides.

So **as written, the writer's Theorem 2 does rest on B's lemma** (u ≥ 0). The writer's numbers are not in danger: B's form covers them, and my own search found four κ with B_q ≥ 4 in all 600 random contexts tried, and in the context above (one piece of 7 nodes serves all four). That second route is a test, not a list. Referee A did not catch this, and neither did the end-to-end runs: they succeed with small B_q.

## By program (own code, from the text; B's and the writer's programs not opened or run)

One command: `sh tools/meet/referee/work_lobster_every_onB/run.sh` (`FULL=1` for the sizes below; needs `python-sat`). Exception to "not opened": after my own tests I read the writer's `checkW.py` and reused its reader on the writer's list for the row a question.

| what | how much | result |
|---|---|---|
| Rules 1, 2, 3 against the count | all class D pieces of 7 to 11 letters, 374 million pairs at 11 | 0 wrong |
| Cut lemma: union over M's start (also inside a short piece), M's place, depths, u = 0 to 7, 10, 13 | 4,800,000 random non-stiff sides with regular stretches, h from 1 to 23 | **never three** bad cuts; two on some hundreds |
| *Free outer ends* | 91 million requests | 0 failed |
| Theorem 1, whole labelling tested; 50 nodes a side and also balanced; t from 59 or 3m + 47 | 1,200 requests (seeds 11 to 14; tool A 646, tool B 554), 201 to 394 nodes | all right |
| Theorem 1, pieces, sizes and cuts only, one part of 50 nodes | 112,655 requests | at least 3 cuts in the window, at most 1 bad; least spare: Y 0 |
| Theorem 2, whole labelling tested, my own Lemma W pieces | 224 requests, 5,800 to 8,200 nodes; t = N = 90 and 91, and X̂_O = N + 222 (14) and N + 223 (10) | all right |
| Proposition 3 and §7 by complete search | 54 small words of the two 1-3 families; three kind II words; the 191-node count | no wrong parity |
| the count (my code) against complete search | a small sample only (7 excluded pairs) | none labelled |

**Limits.** The cut hunt is random, not exhaustive (referee A did all words to 15 letters for the older form). My long labellings are built from short ones by joining and blocks, and every one is tested from the definition, so the builder cannot give a false pass. Many of the Theorem 2 requests are at random places inside each row, not all at t = 1,455. **Machine-only, unchanged:** Statement D and Lemma W (my searches found a piece for every request, which is not a closed list).

## The free fifth

The kind II example of §7 has a short proof for every length. Let w = 1 2 (0 2)^a **1** (2 0)^b 2 1 with v the spine node of the bold letter. All letters 0 have their spine node on v's colour and all letters 2 on the other. So the other colour has no node with 2 neighbours, and on v's colour every node except v has exactly 2 neighbours (there are no leaves there). With S the number of nodes of v's colour, the two-nodes add up to S(S − 1)/2 − place(v), so by the count place(v) ≡ S(S − 1)/2 − (A − 1)(C − 1) mod 2. ∎ (Agrees with the three small words above. Offered for §7 if the helm wants the "for instance" proved; read by nobody else.)
