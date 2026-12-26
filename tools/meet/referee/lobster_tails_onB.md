# Referee on reader B's proof: long tails with a leg on every second spine node (26 Dec 2026)

**Verdict: all three new parts and the skeleton stand.** I found no counterexample and no missing case. The pasting lemma needs one wording repair (two lines); the other notes below are optional.

Under review: [`lobster_tails_26dec.md`](../../../notes/proofs/lobster_tails_26dec.md), §§1–6. **Not reviewed: its §7** (the corollary). Programs: [`work_lobster_tails_onB/`](work_lobster_tails_onB/), written from the text; they share no code with the other three. I had read reader B's programs before writing mine. Output: [`result.txt`](work_lobster_tails_onB/result.txt).

| Item | Verdict | Repair |
|---|---|---|
| (i) Pasting Lemma, Lemma 2, Proposition B | **stands with a repair** | lines 110 and 116: "finished steps" must read "steps before i or after j" (§1) |
| (ii) Lemma 1, allowed stays allowed | **stands** | none |
| (iii) sides differ by at most 3 | **stands** | none needed; a proof by hand can replace the list (§3) |
| Skeleton, "excluded" | **stands** | line 5: say that "within 4 of the top" means depth at most 3 |

## 1. Pasting with window width K

**The repair.** A step *between* i and j can be finished: this happens in 3,359,697 of the 14,724,884 states I formed. Line 110 then gives such a step two instructions (keep f; take f\* raised), and line 116 counts its edges a second time, although "once each" is claimed. Nothing breaks, because by (†) both instructions give the same place. With "steps before i or after j" in both lines the proof is right as it stands: those steps are exactly the ones not replaced, all of them are finished, and their edges and the edges inside i, …, j are two separate lists.

**Line by line, no other gap.** The points I tried to break:
* *A spine end unfinished in one labelling, and an inner step in the other.* The extra used edge at the seam belongs to the kept part, so nothing is lost or counted twice.
* *Lemma 2 when the pasted part comes from another word.* The first unfinished step at t′ is the same in W and w, also when it is step i itself.
* *Is the lengthened stretch really the body?* At t at least 2K + 1 + 4 ≥ 7 steps alternate (K ≥ 1, since step i always has a placed node), and other stretches have at most 3.
* *4 steps per block.* 8 more nodes, and an even number of steps on each strand.

**Test on two different labellings.** Reader B's test pastes a labelling with itself only. I took every sum t of all 311,093 stored labellings and pasted pairs of different labellings:

| The two states | Pasted | An α-labelling with the ends kept |
|---|---|---|
| **equal** | 6,400,957 (727,810 give a new word; in 59,401 a spine end is unfinished in one only) | **all** |
| differ only in item 1, the places taken above the lowest empty ones | 1,255,588 | 0 |
| differ only in item 2, t − α − β | 1,300,594 | all: see below |
| differ only in item 3, letters and sides | 3,099,546 | 708,763, all with α = β in the first |
| differ only in item 4, which nodes are placed | 3,034,518 | 7,218 (11 more with an end moved) |
| differ only in item 4, their places | 7,202,658 | 96,365 (367 more with an end moved) |
| item 5: exactly 2K steps in the second | 408,145 | all |
| item 5: fewer than 2K steps in the second | 0 found | – |
| item 5: steps of the second do not alternate | 412,871 | all, but the word is no longer a lengthened one |

Lemma 2: 11,596,278 earlier states compared after pasting, none changed.

So items 1, 3 and 4 are needed: drop one and pasting fails in most cases. The hypothesis is sufficient, not necessary. Two items ask for more than they must, which does no harm:
* *Item 2 follows from the others.* The number of used edges is t. Each step before i or after j has as many used edges as nodes (count the edge towards the middle), so t − α − β = (places taken above α, β) − |Q| + (used edges inside Q). If two states differ only here, by c < c′, the edges with relative sums c, …, c′ − 1 join nodes that are already placed in both. So the first labelling, read c′ − c sums later, has the same places and the state of the second.
* *"More than 2K" could be "at least 2K".* With exactly 2K steps only a used edge between the two groups could hurt, and item 2 rules it out.

**The K needed.** The proof names no value. Least K at the marked sum: 1 for 252,709 labellings, 2 for 57,287, 3 for 1,096, 4 for one. **K = 4 works for all 311,093**, and K = 3 for the 119,549 of §5. At t + 8 at least 16 steps are unfinished, so 2K = 8 leaves room. Reader B's program does not fix K: it takes the least one for each labelling. That is allowed, since Proposition B treats one labelling at a time. Suggested for line 101: "(with a number K, which may depend on the labelling; K = 4 always does here)". The K must be the same at both sums: with a larger K at the earlier sum the state got lost 1,466 times.

## 2. Allowed stays allowed

All three parts hold, including the case where the forcing from the top is lost. For part 2 the point is that the two lists of nodes in "excluded" do not change, so knowing *more* nodes in w changes nothing. The proof of turning is right too.

My own version of "excluded" (from the text of §2): 2,413,371 normal pairs at 19 to 80 nodes, 9,368 excluded, none against part 1, 2 or 3. An excluded pair becomes free 214 times, always at q = G − 1, so the condition in part 3 is needed. Turning: 325,098 pairs at 19 to 26 nodes, none bad.

## 3. The sides differ by at most 3, by hand

A step with a leaf gives one node to each side. Every other step gives its own side one node more. Steps alternate sides. So the difference is a sum of signs + − + − … along the spine, with 0 at each step with a leaf.

Let s be the sign of the first body step. The body gives 0 (even length) or s (odd length). An end of at most 3 steps, read away from the body, has signs opposite to the body step beside it, then equal, then opposite. It therefore gives at most 2 in the opposite direction and at most 1 in the same direction.
* *Odd body:* both ends lie beside sign s. Total at most 1 + 1 + 1 one way and 2 + 2 − 1 the other: 3.
* *Even body:* the ends lie beside s and −s. Total at most 1 + 2 either way: 3. ∎

This holds for every size and does not use "no 0 0 0". So the row "one program" in §8 of the proof is no longer a weak point. Checked for all pairs of ends and bodies of 4 to 9 steps: the largest difference is 3.

## 4. The skeleton

* **Every pair of the statement has a normal form.** If p ≤ 2, "not both below 4" gives q ≥ 4.
* **Every n is covered.** n ≤ 46 all q; 47 to 72 with q ≤ 11: small sizes. n ≥ 47 with q ≥ 12: cuts. n ≥ 73 with q ≤ 11: blocks. The induction uses only pieces with at least 19 and fewer than n nodes, for all three exceptional pairs too (pieces of 19 and 60 nodes at the start).
* **"Excluded" has one meaning throughout.** My count from the text alone gives the same three totals as the tables: 1,025,193, 119,552 and 199,180. The writer's `solve.h` has a balance test as well; reader B compared the two to 60 nodes, but the proof uses 61 to 80. I ran the same comparison there: 1,174,890 pairs, no difference.
* **Cuts.** All 199,180 pairs at 47 to 54 nodes have a good cut; 258,956 lengthened cuts, none false. The three pairs at 79 nodes: cut right, and lengthened once right.

## 5. Not checked

* §7 of the proof, as asked.
* The searches and the big tables were not run again. The small-size labellings of reader B were not read. I tested referee A's 311,093 labellings as places and sums, but did not recount which pairs they reach.
* All pasting tests use labellings of 44 to 88 nodes made by one program (referee A's). Pairs were sampled inside each group of equal keys, and labellings were compared within 56 separate parts, not all with all.
* No literature search.

## 6. Command

`sh tools/meet/referee/work_lobster_tails_onB/run.sh DIR` (about 1 minute on 4 cores; needs `SCRATCH_URL`). The comparison with `solve.h`: `agree 61 80` in [`check_lobster_tails/`](../../../notes/proofs/check_lobster_tails/).
