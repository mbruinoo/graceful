# Deciding read of the later pages of README §43.8 to §43.10 (30 Dec 2026)

**No gap found. All six pages stand; two sentences need a small wording repair (one in the README, one in page sixteen).** Everything
rests on Statement D (README §43.4), which was not re-examined. No status is changed here.

| page | verdict | what was hardest to break |
|---|---|---|
| **most used lemma:** joining rule and rough-to-nodes, [`long_arms_8_B`](../../../notes/proofs/long_arms_8_B_29dec.md) §2.4 and §3 | **stands** | an edge skipping many blocks; a free point moved at several levels |
| 43.8 [`long_arms_4_B`](../../../notes/proofs/long_arms_4_B_29dec.md) | **stands** | the depth of a in A (at least 5) when m = 2: met with nothing to spare |
| 43.8/43.9 [`long_arms_short_B`](../../../notes/proofs/long_arms_short_B_29dec.md) (Theorems A to D) | **stands** | words only just "open"; 75 nodes gives 20 letters |
| [page twelve](../../../notes/proofs/long_arms_12_B_29dec.md) | **stands** | the two holes in kind F over kind N |
| [top junction](../../../notes/proofs/top_junction_B_29dec.md) | **stands** | the margin μ when all three are single stretches |
| [page fifteen](../../../notes/proofs/long_arms_15_B_29dec.md) | **stands** | the edge of a three-piece stretch that moves down |
| [page sixteen](../../../notes/proofs/long_arms_16_B_30dec.md), 300·8^H included | **stands**, one sentence to repair | room through several levels; the mirror image |

## Repairs (wording; no proof changes)

1. **README §43.10, "Lopsided junctions above one another".** The paragraph sets ℓ = fewest nodes on an end stretch *that is not a small
   S*, then says "the conditions of the first theorem hold". Read with that ℓ, a parent stretch may have ℓ/(100·8^H) nodes, as many as
   the largest S allowed and more than a smaller S. The proof does not cover that: page sixteen §1 says "S counts in ℓ there" and uses
   W ≤ S*/800. Add: "in the conditions of the first theorem ℓ is taken over all end stretches, the small S included".
2. **Page sixteen §3.1, below the table.** "At most three of these occur, each at most ρ + 5 v" is not so: the bottom always loses 2.4 v,
   so for X − Y large all four places are missed (bottom, near Y, near X, top). Example ρ = 0: 2.4 + 4.2 + 4.2 + 2.8 = 13.6 v. The bound
   stands: X − Y ≥ ρ + 0.8 v gives at most 2.4 v + 2(ρ + 4.2 v) + (ρ + 2.8 v) = 3ρ + 13.6 v; smaller X − Y gives at most
   3ρ + 10.2 v, since what is missed at the bottom and what is missed near Y and X trade against each other. Both are under 3ρ + 15 v.

## 1. The most used lemma, attacked first

Pages twelve, fifteen, sixteen and the top junction all use the joining rule and §3 of the page of the first two theorems. (Below all six
pages lies Lemma 1 of Statement D's file; see 2.)

* *The rule.* An old edge across the gap whose boundary is at or above the gap is short by w, so its free end moves up; below the gap, down.
  By (a) it has a free end, by (c) no piece pays twice at one level, and m(P) = m(N) + w pays for every level once. The new edges and new
  boundaries are three and three. A–u and u–R are never separated later: only the gap above the root block is opened, and no pinned pair
  crosses it.
* *Rough to nodes.* The sum condition is exact however many blocks are skipped. 8K + 3, 8K + 4 and 2E were re-derived.
* *What the later pages change:* three pieces (two cuts: still at most 2K off at a boundary), S inside B (four new boundaries, four edges),
  the mirror image (three and three). Each keeps (a) to (d) and at most one free end a piece, which is all §3 uses.

*Test.* [`engine.py`](work_deciding_43_later/engine.py) does not move free points as the proof does. It keeps the order of the blocks and
which edge owns which boundary, **solves** each free point from the finished line, and tests everything from scratch. Then it rounds to
nodes with cuts and colour differences pushed to their limits, computes the place each free end must take from the edge sum, and tests every
pinned pair for the exact sum.

## 2. Page by page

**Lemma 1** (which words the count mod 2 can touch): read again by hand, stands. The inner letters 3 put odd nodes on both colours.

**43.8, `long_arms_4_B`.** Root (disjoint C(u), C(v) would make each outweighed branch bigger than the other), cuts (+22 to +25; lower piece
at least B(v) + 19), all of (P) and (Q), and the skipping edge (δ + β): right. For m = 2, σ₁ ≥ β₀ + 12, four nodes go, δ ≤ 2: depth at least 5,
as D needs. All 20 rows right.

**43.8/43.9, `long_arms_short_B`.** Fact 3: all three requests are D's. Orders I and II are complementary (o ≥ r + c, o ≤ r + c − 1) and the
place asked exists in each. Theorem C: shortening R_X leaves the conditions on X₁, Y₁ alone. Theorem D: the common part keeps a spine end
through condition 4; the cut of R leaves 100 − 25 = 75. The most nodes in a mixed word of 19 letters is 74 (own count).

**Page twelve.** The three-piece table, the numbers c, d, α, β, and each line of kinds N and F (distances between the four hole centres:
D/2, D + w, D − w, 3D/2 against 14 W, 15.5 W, 17 W): right.

**Top junction.** u has length 0, so nothing moves; three edges, three boundaries. 24·8^H w ≤ 0.24 ℓ < |P|. K ≤ 10.5·2^H − 5 and the
colour count: right.

**Page fifteen.** All distances of 2.1, the four rows of 2.2 and their overlaps, the three rows of 2.3 and the four missed intervals: right.
The bound Y ≥ 4S + 12v is what the three-piece range needs (3S + 3w + 11.8v).

**Page sixteen.** Room passes down as σ and is spent once at each level; S itself keeps S·2^(−H) − v − w − HW, which is positive because S
counts in condition 1 (repair 1). The mirror: an edge that had room upwards needs it downwards, and has it. The two families of §3.2 overlap
because 3Q₂ − Q₁ ≥ 0.1 Q₂ ≥ c. 78 S* and 28 S* re-added; 300: 3·80/300 = 0.8, plus terms in W, below 0.82. **300·8^H stands.**

## 3. Own programs

In [`work_deciding_43_later/`](work_deciding_43_later/). No checker of the authors, readers or referees was opened or run; the tables' data
files were read. Sizes are the theorems' own, many at their limits.

| program | what | result |
|---|---|---|
| `test8.py` 1–4, 60 | most used lemma, heights 1 to 5 | 2,880 labellings, 0 failures; least free place or depth 68 (5 needed); with two boundaries exchanged: none accepted |
| `test12.py` 1–4, 60 | page twelve, heights 1 to 4: claim 3.2 on 1,162 junctions, exact sets | 1,768 labellings, 0 failures; largest hole 4 W (14 W allowed) |
| `test15.py` 1–2, 150 | page fifteen, X − Y at both limits, one junction above | 6,110 labellings, 0 failures; at most 5.7 v missed (16 v allowed), all inside the four intervals |
| `test16.py` 1–2, 60; 3–4, 25 top | page sixteen | 4,766 labellings and 196 top nodes, 0 failures; at most 3 S* missed on stacks, 6.2 S* over a balanced core (80 S* allowed) |
| `testtop.py` 1–2, 60 | top junction, heights to 4 | 960 labellings, 0 failures; at least 99 % of the smallest branch is good |
| `words.py` 1–3, 400 | rows of all three tables (20, 608, 210) and a start for every word (60,705 and 3,888); stacks in exact node counts for Theorem A (1,200), 43.8 (600), Theorem D (1,200): every joining sum, every request against D | 0 failures |
| `kinds.py` | all cases, cut stretches included, do occur; one place moved by one | 50 of 50 refused |
| `small.py` 1–2, 6 | Theorem C stacks (1,146); Theorem A, **whole small trees**, pieces labelled by CP-SAT, tested from the definition | 0 failures; 11 of 12 trees finished; in the 12th the solver ran out of time on one piece of 102 nodes, places 18 and 1 |
| `long1.py` 2 | that piece, by taking end pieces off (CP-SAT; another seed may be needed) | labelled as asked, tested from the definition |
| `edge.py` 1 | words with one inner letter breaking the pattern, 26 to 32 nodes, the places fact 3 asks | 529 of 529 labelled |
| `ctl15.py` | X − Y = S/2 (page fifteen); equal over equal at 1/400 (page twelve's own exclusion) | misses 6,409 v; three gaps, as the pages say |

The sets missed are smaller than the bounds because the program uses every row at once; the pages name fewer rows.

## 4. Not checked

* Statement D and its computations. In `test*.py` and `words.py` it is an oracle: requests are tested for being ones it allows.
* No whole tree of pages twelve, fifteen, sixteen or the top junction was labelled; the sizes there are far too large for the solver.
* The rounding test takes colour differences as free numbers up to 2e, not from real words (harder than real words).
* That the tree's root can be chosen (43.8 §4.1, Theorem D) was checked by hand only: the program makes trees already rooted.
* The first two theorems of §43.10, except the lemma of §1; the older theorem of 43.9 (`long_arms_B`); README §43.11; prior work; the
  first writers' pages, referee reports and pictures.
