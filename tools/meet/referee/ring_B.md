# Referee ring_B: out of the zigzag trap, `src/escape/WRITEUP.md` §3, §4, §5

**Result.** The rule works for all sizes, and it is blind to the host tree: outside the core the argument uses only that every bracket passes over
the gap. **The depth law is right at every size**; the argument in §5 is complete. It also gives something the write-up does not say:
**a turn at depth t needs at least 2t + 1 leaves, so the table's leaf counts are the least possible.**
With 2-steps no turn was found in a much wider search: from *every* core of 20 nodes, at every depth t ≥ 1, growth stops after at most 5 leaves.
That is still a search, not a proof.
Three sentences need repair: where the leg starts (§3 below), "only at depth 0" (§4) and "never brings a leg back to depth 0" (§5).

Refereed text: [`src/escape/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/escape/WRITEUP.md). My code, sharing
nothing with it: [`work_ring_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_B)
([`runall.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_B/runall.sh) repeats every number). I did not read `ring_A.md`.

| claim | verdict |
|---|---|
| Lemma 1 (the outside is blind), and its remark on 3-steps and leaves | **NO GAP FOUND** |
| Lemma 2 (ring), both forms | **NO GAP FOUND** |
| Theorem of §3 (a turn repeats for ever) | **GAP REPAIRED**: one line missing, the joining bracket must also pass over the inner core |
| the table: 8 certificates, leaves, 3-steps | **NO GAP FOUND** (own checker) |
| "on any tree with a gap under every bracket a bare leg can be grown for ever on any node 1 to 8 slots from that gap" | **GAP REPAIRED**: host arbitrary, yes; but the tower starts with a leg of 5, 9, 9, 11, 13, 15, 17, 19 nodes (t = 1 … 8), not with the bare host |
| legs a, b and a, b, 1 from the single edge, b = 2 … 17, a ≥ a₀(b) | **NO GAP FOUND** (own checker for all 16 start towers) |
| "frozen, a leg grows for ever only at depth 0" (§4) | **FALSE** as written, 3 nodes; **GAP REPAIRED** with "while v stays on slot 0" |
| three long legs: 72 pairs except 2, 2 | **NO GAP FOUND**: 71 pairs yes, 2, 2 no (own search). Two words needed for 1, 1 |
| depth law (i) and (ii) | **NO GAP FOUND**, all sizes; listed to 21 nodes, 0 wrong |
| "laying long brackets first never brings a leg back to depth 0" | **FALSE** as written, 2 nodes; **GAP REPAIRED**: true while more than t slots are left |
| "a turn with bounded depth can feed one leg only" | **GAP REPAIRED**: exact form below |
| 2-steps give no turn, the cases listed in §3 | **NO GAP FOUND**, and widened a lot. **Observation**, not proved |

---

## 1. What is proved, exactly

> Let R be a graceful line of a tree with v on slot 0 and a gap under every bracket. Let w be any node of R (w = v allowed) with exactly t slots
> between w and the gap, 1 ≤ t ≤ 8, and let c(t) = 5, 9, 9, 11, 13, 15, 17, 19. Then there is an endless sequence of graceful lines, all with v on
> slot 0: the first is the tree R with a bare leg of c(t) nodes on w, and each next one comes from the one before by a leaf at the tip of the
> leg (sorted-gap insert) or by moving at most 3 brackets, the tree unchanged. So R with a leg of a nodes on w is graceful with v on slot 0 for
> every a ≥ c(t).

For t = 0 the same holds from the first node on, with no 3-steps (throat lemma,
[README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). It is computer-assisted only through the 8 certificates.
In my view these are now fit for **Proved** once the other referee agrees.

**Not** proved: a tower from R itself up to a leg of c(t) nodes; t ≥ 9; one rule for all b.

## 2. Lemma 1: the host really is arbitrary. NO GAP FOUND

Let R have r nodes. What the argument uses about R:

* its brackets have lengths 1 … r − 1, once each;
* each passes over the gap;
* w is t slots away from the gap.

Put m nodes into the gap. Every bracket of R becomes m longer: lengths m + 1 … m + r − 1. The core has 1 … m − 1. The joining bracket goes from
number t to number t + m, length m. Together 1 … m + r − 1, once each. Nothing else about R enters: not its shape, its degrees, or where v is. It need
not even be a tree. If v is on slot 0 of R it stays there, because the gap lies to its right.

*3-steps.* Core numbers turn into slots by a shift, or a shift and a mirror. Both keep "same place" and "other place" of a bracket, so j brackets
moved in the core are j brackets moved in the line.

*Leaves.* A leaf goes into gap g of the core, g > t, over which the k longest core brackets pass. In the whole line the brackets over that place are these
k, the joining bracket (from t to t + m, and t < g ≤ m), and all of R's. These are exactly the longest ones. The distance rule is unchanged: the
line has m + r nodes and k + r brackets over the gap, and (m + r) − (k + r) = m − k. For g ≤ t it fails: the joining bracket would have to grow and does not pass over the gap. So "g > t" is
necessary, not a convenience.

**Tested on hosts that are not paths**
([`lines.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_B/lines.py)). Every whole line is tested from the
definition: slots, lengths, tree, v. Every leaf is tested twice (take it off and close the slot; and the sorted-gap rule itself), and every
3-step by counting brackets by length. The core is tested at every level of nesting.

| hosts, leg grown to 90, 120 or 160 nodes | hosts | largest host | largest degree | lines | wrong |
|---|---|---|---|---|---|
| random trees with a gap under every bracket (41 of them not caterpillars) | 120 | 24 | 23 | 43,194 | 0 |
| caterpillars, built by throat inserts as in README §29 | 60 | 44 | 11 | 18,715 | 0 |
| not trees at all: any brackets of lengths 1 … r − 1 over one gap | 40 | 44 | | 13,679 | 0 |

All depths 1 to 8 occur in each row. The author's own `check.py hang` also passes (109,928 lines).

## 3. Lemma 2, the theorem, the table

**Lemma 2. NO GAP FOUND.** With M = m + 2t the ring is t − i, M − t + 1 + i for i = 0 … t − 1, then 0.

* Its lengths are m + 1 + 2i and m + 2 + 2i, so m + 1 … m + 2t.
* It uses 0 … t and M − t + 1 … M, which leaves M − 2t = m slots for H.
* H mirrored is z → M − t − z. Its first node is on M − 2t = m, joined to 0 by length m. Slots 1 … t lie between.
* m ≥ t + 1 holds, as H has a node on number t.

The second form checks the same way: lengths m + 1 … m + 2t + 1, H from M to 2t + 1, no mirror.

**The ring is the only one with 2t + 1 nodes.** By §5 its last node is t + 1 away from H, which is slot 0. Close up H, and the ring is a graceful path with
an end on slot 0. There is only one such path of each size, the zigzag.

**Theorem. GAP REPAIRED.** "By Lemma 2 this X is a core of the whole line." Lemma 2 speaks of the brackets inside the big core, and Lemma 1 of the outside.
The bracket that *joins* the big core to w is in neither.
*Repair:* it goes from number t to number t + M + 1. X lies on t + 1 … M − t. So it passes over X. ∎ (Here it matters that the ring starts on t, the
innermost low slot.) Then every bracket except those of X and its joining bracket passes over X; X hangs at depth t; Lemma 1 applies again, in the mirror.

**The table. NO GAP FOUND.** All 8 certificates pass: 3, 5, …, 17 leaves; 5, 15, 21, 25, 25, 28, 39, 50 3-steps; never more than 3 brackets; the last line is the
ring with X inside. My own search for shortest turns, over all X of the given size:

| t | nodes of X | leaves | fewest 3-steps | in the table |
|---|---|---|---|---|
| 1 | 5 | 3 | 5 | 5 |
| 1 | 6 | 4 (second ring form) | 6: the "1.5 per leaf" of the write-up | |
| 2 | 9 | 5 | **8** | 15 |
| 3 | 8 | 8 (second form) | 8: the "one per leaf" | |

**The headline. GAP REPAIRED.** "A bare leg on w can be grown for ever" reads as if one could start from R. One starts from R with c(t) nodes on w; that
line is written down, not reached. A leg shorter than t + 1 nodes cannot be a core at all, since its first node has to stand on number t.
For a from t + 1 to c(t) − 1 cores exist (t ≤ 10, every size from t + 1 to 18: **Observation**), so those trees are graceful too, but nothing says the lines are
joined by steps. §4 says this for three long legs; the headline (item 3) and the first bullet of §4 should say it as well.

## 4. Which trees

* **Legs a, b and a, b, 1. NO GAP FOUND.** In the zigzag on b + 1 nodes the low side has ⌈(b + 1)/2⌉ nodes with v lowest, so v has depth ⌊b/2⌋. A leaf on v goes
  outside the last slot; every old bracket still passes over the gap and v's depth is the same. My checker follows all 16 towers from the
  edge: each step legal, each size met, and the last line lies in turn 0 of the certificate (turn 1 for b = 2, 3). The values a₀ = 9, 9, 12, 12, 9, 9, 11, 11,
  13, 13, 15, 15, 17, 17, 19, 19 are right.
* **"Frozen, a leg grows for ever only at depth 0". FALSE** as written. Smallest case, 3 nodes: brackets 0–2, 0–1, leg on slot 2. The gap is between 0 and 1,
  so the depth is 1, and the leg grows for ever as an end node, winding round the outside. The path law has this second case. It moves slot 0.
  *Repair: "while v stays on slot 0".* Argument. Suppose the leg grows for ever. By the path law w and each new node, when it is the tip, is an end node or
  has depth 0. If a tip y has depth 0, so had its parent before y went in: all brackets but y's pass over y, so all old ones passed over the gap
  beside the parent. Going back, w has depth 0. Otherwise every new node is an end node, on the last slot, because v holds slot 0. A
  leaf put outside the last slot has the longest bracket, so it hangs on slot 0, on v. The second new node hangs on the first, not on v:
  contradiction. ∎ Listed: all throat lines on at most 7 nodes, every w. Depth 0: 159 of 159 for ever. Depth > 0: 336 of 336 stop
  after at most 2 nodes with v held, and 146 of them, all end nodes, go on for ever with v free
  ([`frozen.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_B/frozen.py)).
* **Three long legs. NO GAP FOUND.** 72 pairs with b + c ≤ 17, of which 2, 2 has no such line and the other 71 have one (own exhaustive search), depth at most 8. For
  1, 1 v has depth 0, which is not in the table; the throat lemma does that case.

## 5. The depth law: true at every size

**(i) NO GAP FOUND.** All steps were redone by hand. Even K: d + d′ = K/2 + 1. Odd K: (K + 3)/2. Depth is distance less 1, so both give ⌈K/2⌉ − 1.

**(ii) NO GAP FOUND.** Two points to spell out, both true. The k outer nodes alternate because each outer bracket passes over the whole inner core. The first node
is on the low side because the high side starts at number l + m′ > t. Then d = l − t, and d + d′ − d = t + 1 in both parities.

**Listed**, every graceful path to **21** nodes: 141,102 throat paths (each counted from both ends) and 32,515 cores inside cores with m′ > t, 0 wrong
([`depthlaw.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_B/depthlaw.cpp)).

**The condition m′ > t is exact.** An inner core of m′ nodes has its first node on one of m′ slots, so its depth is at most m′ − 1. If m′ ≤ t the depth *must* be
smaller than t (32,515 cases, equal in 0). So: *the inner depth is t if and only if m′ > t.*

**New corollary: a turn needs at least 2t + 1 leaves.** Let X lie inside with k nodes round it. X is again of depth t, so m′ = |X| > t. The first node
is at distance d = l − t ≥ 1, so l ≥ t + 1. As l ≤ (k + 1)/2, k ≥ 2t + 1. ∎ This holds for every kind of step, not only 3-steps.

**"So laying long brackets first never brings a leg back to depth 0". FALSE** as written. Smallest case: the core `1 0` (2 nodes, t = 1); after its one bracket
the last node sits at depth 0. *Repair: "as long as more than t slots are left".* That is all the later sections need.

**"A turn with bounded depth can feed one leg only". GAP REPAIRED.** The exact statement: let leg a end in a core of m nodes at depth t, and let the end of
leg b have depth s with respect to the same gap. Take the core out; what is left is a path of K = a + b + 1 − m nodes with every bracket over the gap, so by
(i) **t + s = ⌈K/2⌉ − 1**. If both stay at most B then K ≤ 4B + 2. So once the frozen part is longer than that, at least one of the two ends is far
from the gap. Also, two disjoint cores of 2 or more nodes cannot be there at once: each one's brackets would have to pass over the other. "One leg only" is a fair
reading of this for rules that keep a core; it is not a statement about all rules.

## 6. 2-steps

**The cases in §3 are right** (t = 1 with 5, 6, 7 nodes; t = 2 with 9, 10; t = 3 with 9). The wider search does not look for a turn. It takes **all**
cores of depth t on m₀ nodes and follows everything that leaves and 2-steps can reach. If the set becomes empty, no endless tower passes through
size m₀, so there is no turn with |X| ≤ m₀, with any number of rings and either ring form
([`all_cores.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_B/all_cores.cpp)).

| t | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 to 12 | 13 | 14 | 15 to 19 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| most leaves from any core of 20 nodes | 2 | 5 | 3 | 4 | 5 | 5 | 5 | 5 | 5 | 3 | 2 | 0 |
| larger start: nodes, most leaves | 28, 2 | 24, 5 | 24, 3 | 23, 3 | 22, 5 | 22, 4 | 21, 5 | | | | | |
| leaves a turn needs (§5) | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 to 25 | 27 | 29 | 31 to 39 |

* **Observation.** With leaves and 2-steps inside the core there is no turn from a core of at most 20 nodes at any depth t ≥ 1 (28 for t = 1, 24 for t = 2, 3). By
  Lemma 1 this holds for every host, bushy or not.
* The number of leaves does not grow with the size of the start. If "never more than 5 leaves" were proved, §5 would rule out 2-step turns for every t ≥ 3 at once.
  **I have no proof of it.**
* **Proved here (one reader): a 2-step inside a core always moves the tip to another slot.** Cut two brackets: pieces A, B, C, with A keeping the first
  node and C the tip. If the tip stays, then B is turned round in place. Let a be the end of A, b₀ and b₁ the ends of B (different), c the start of C. Two different lengths
  {|a − b₀|, |b₁ − c|} = {|a − b₁|, |b₀ − c|}. If |a − b₀| = |a − b₁| then also |b₁ − c| = |b₀ − c|, and a and c are both the midpoint of b₀, b₁, so a = c. If
  |a − b₀| = |b₀ − c| then also |b₁ − c| = |a − b₁|, and b₀ and b₁ are both the midpoint of a, c, so b₀ = b₁. Both impossible. ∎ So the 3-steps that leave the tip in place,
  about 40 % of them for t = 2 to 8 by the write-up's §1, have no 2-step counterpart. That is a real difference between 2 and 3, but not a proof that 2 fails.
* **Not confined to the core.** Paths with legs a, b, v on slot 0, any two brackets may move, leaves only on leg a, started from *every* line on 18 nodes. The set dies
  for each b = 2 … 8: last leg reached a = 25, 32, 34, 41, 26, 30, 23. (b = 1 lives: v has depth 0 there.) **Observation:** no endless 2-step tower with leg b fixed
  passes through legs 17 − b, b. This agrees with [`src/renumber`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/renumber/WRITEUP.md): legs 40, 8 not reached.
* **Still open:** larger cores; and 2-steps not confined to a core on trees where v has degree 3 or more. There `src/renumber` found almost no
  misses to 16 nodes, so the paths above say nothing about them. README §32's question about steps that choose a new line is therefore answered *yes* by 3-steps, for the
  trees of §1, and stays open for 2-steps.

*Controls.* With 3-steps the same program finds the turns of §3. At t = 0 the zigzag lives. The 2-step and 3-step routine agrees with brute force over all pairs of cores
to 14 nodes (larger lists skipped; 7,166 pairs two brackets apart, 0 disagreements). Two generators of start lines give the same counts.

## 7. Not refereed

§§1, 2, 6, 7 of the write-up; the 1,000-node run for b = 2; the claims on larger t. No literature search was made.
