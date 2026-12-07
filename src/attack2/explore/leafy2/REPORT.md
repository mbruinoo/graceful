<!-- Helper hand-back, saved verbatim by the coordinator. -->

Leafy trees, second pass: the conveyor

Conjecture L is not proved. What I found is a drawable mechanism that builds every leafy tree checked, a proved diameter-4 family built on it, and a precise statement of the step still missing.

**Main finding.** When you insert a leaf at a usable gap, the gap does not close. The half of the gap on the receiving side is usable again, with the same length `r`. The two receivers then walk towards each other one step per insertion: picture two first-in-first-out queues of length `r−1`, one on each side of the gap (the "conveyor").
- **One conveyor:** build a caterpillar by end insertions, then insert only at one conveyor gap. This reaches every leafy tree on n ≤ 15. It first misses at n = 16 (937 of 939).
- **Two conveyors:** run one after the other, they reach every leafy tree on n ≤ 17 (1,765 of 1,765), and 47,140 of the 47,631 buildable trees at n = 17.

Everything is in `/home/user/graceful/src/attack2/explore/leafy2/`. `run.sh` rebuilds every output, and `EXPECTED.txt` holds each prediction, written before its run, with the outcome. Nothing was committed. The harness refused to let me write `REPORT.md` (subagents may not write report files), so this message is the report. Note that the coordinator's own commits already contain some of my working files from this directory.

Notation as in README §15: gap `g` is usable with length `r` iff the brackets crossing it are exactly `{r..m}`; its receivers are labels `g−r` (left) and `g+r−1` (right).

### 1. Lemma C, the conveyor (Proved, awaiting referees)
Let gap `g` be usable with length `r`, with 1 ≤ g ≤ m.
- **Feed the left receiver `a = g−r`.** Afterwards gap `g` (now between `g−1` and the new point) is usable with length `r`. Its receivers are `a` again and the vertex at old label `g+r−2`.
- **Feed the right receiver `b = g+r−1`.** Afterwards gap `g+1` is usable with length `r`. Its receivers are the vertex at old label `g−r+1` and `b` again.
- **End insertions** keep any usable gap usable, with the same `r` and the same receiving vertices; after a gap-0 insertion the gap's index goes up by one.

*Proof.*
1. The old crossing brackets have lengths `r..m`. After the insertion they straddle the new point, so they become `r+1..m+1` and cross both gaps beside it.
2. In the left case the new bracket `[g−r, g]` crosses new gap `g`.
3. A bracket that did not cross old gap `g` lies wholly on one side, and still misses new gap `g` after the shift.
4. So the crossing set of new gap `g` is `{r} ∪ {r+1..m+1}`. The right case is the mirror image.
5. An end bracket has length `m+1` and crosses every interior gap, so the crossing set becomes `{r..m+1}`. ∎

Checks: every graceful placement with n ≤ 9, 28,752 insertions, 0 failures (`checklemma.py`). The forward generator also checks it on every insertion it makes: 15.5 million at n ≤ 17, 0 failures.

**The picture.** Each side is a queue. Feeding `A` pushes the new vertex into the right queue next to the gap; `B` is then finished, and the next vertex in the right queue becomes `B`. Feeding `B` is the mirror image. A vertex waits r−1 steps, then gets all its children in one burst, then is never fed again.

**Lemma E, ends first (Proved, awaiting referees).** A build that uses only end insertions and one conveyor can be reordered so that all end insertions come first. So "ends plus one conveyor" is the same as "a caterpillar, then one conveyor run".

*Proof.* An end insertion that comes right after a conveyor insertion at an interior gap can be swapped with it:
- A conveyor insertion at `g ≥ 1` does not move label 0, so a top insertion joins the same vertex either way.
- A conveyor insertion at `g ≤ m` keeps the top vertex on top, so a bottom insertion joins the same vertex either way.
- By Lemma C the gap survives the end insertion with the same receivers, so the conveyor insertion is still available and gives the same edges.
- A conveyor opened at an end gap is itself an end insertion, and its gap is interior afterwards. ∎

The data agrees: dropping end insertions after the conveyor starts gives identical shape counts for n ≤ 16.

### 2. How far one conveyor goes (Observation, n ≤ 17; `conveyor*.out`)

| n | buildable trees, one conveyor | leafy trees, one conveyor | leafy trees, ≤ 2 conveyors |
|---|---|---|---|
| 12 | 531 / 547 | 82 / 82 | 82 / 82 |
| 13 | 1,241 / 1,290 | 140 / 140 | 140 / 140 |
| 14 | 2,942 / 3,122 | 269 / 269 | 269 / 269 |
| 15 | 7,025 / 7,628 | 486 / 486 | 486 / 486 |
| 16 | 16,894 / 18,969 | 937 / 939 | 939 / 939 |
| 17 | 40,692 / 47,631 | 1,759 / 1,765 | 1,765 / 1,765 |

**Fails:** "one conveyor reaches every leafy tree". There are two smallest counterexamples, both at n = 16, and both have buildable placements by other means:
- A centre with one leaf and arms carrying 3, 3, 3 and 1 leaves. A buildable placement: `0-1 0-2 12-15 1-5 2-7 2-8 2-9 6-14 1-10 1-11 4-15 3-15 0-13 0-14 0-15`.
- Two adjacent hubs: one has a leaf and two arms with 3 leaves each; the other has a leaf and two arms with 1 leaf each.

Two side results:
- Adding twin (adjacent-sibling) insertions anywhere changes nothing: the state sets are identical for n ≤ 17.
- A star seed instead of a caterpillar seed is weaker: 811 of 939 leafy trees at n = 16.

This is where the idea came from: the corona of K_{1,k} has exactly one buildable placement with its centre at 0 and no gap-0 insertion, for each k = 4..7 (`starcorona.out`). Its build is a star followed by k insertions, all of length 4.

### 3. Theorem D, diameter 4 (Proved, awaiting referees)
**The rule in words.** Write a conveyor run as a word in `a` (feed the left receiver) and `b` (feed the right one). A run `a^x` gives one left vertex x children and moves the right pointer x places, so it skips x−1 vertices on the right; runs of `b` behave the same way on the other side. So the fed vertices alternate sides, and each fed vertex's number of children is the stride the other pointer takes to the next fed vertex.

**Statement.** Take a tree with a centre c carrying b ≥ 0 leaves and k arms, where arm i is a neighbour of c carrying s_i ≥ 1 leaves. List the arms in some order s_1, …, s_k. Set:
- R = (s_1, s_3, …), the arms fed on the right;
- L = (s_2, s_4, …), the arms fed on the left;
- M = the largest of the partial sums L_1+…+L_{j−1} (for j ≤ |R|) and R_1+…+R_j (for j ≤ |L|).

If b + k ≥ 2M + 1, the tree has a buildable placement with c at label 0 throughout the build.

**Construction.**
1. Set r = M+1 and K = b+k (so K ≥ 2r−1).
2. Build the star with c at 0 and leaves 1..K by top insertions.
3. Gap r is usable with length r. Its receivers are c (label 0) and label 2r−1.
4. Feed the word b^{s_1} a^{s_2} b^{s_3} ….

**Proof.**
- By Lemma C every letter is a valid insertion.
- The left pointer walks over star leaves 1, …, r−1, and the right pointer over 2r−1 down to r.
- The j-th right arm is fed at right index L_1+…+L_{j−1}, and the j-th left arm at left index R_1+…+R_j ≥ 1, so c itself is never fed.
- Every fed index is at most M = r−1, so only original star leaves are fed, each exactly s_i times (the indices strictly increase).
- New points enter the queues at the gap end and are never reached, so each stays a leaf.
- The b unfed star leaves are c's leaves, and label 0 is never touched. ∎

**Extra arm.** One more arm of any size can be appended afterwards by end insertions (Theorem G with z = c).

**Checks.**
- 1,113 random parameter sets up to 60 vertices, every step checked against Lemma IC and the final tree verified (`dia4conv.py`).
- For the corona of K_{1,7} the construction gives exactly the unique placement found by search.
- Worked example, drawn step by step in `example.out`: b = 2, arms 2, 1, 1, n = 10, r = 3, word `bbab`. Result: `0-1 0-2 5-8 2-6 4-9 3-9 0-7 0-8 0-9`.

**Corollaries.**
- Every corona K_{1,k} ⊙ K1 is buildable.
- Every spider with an odd number of legs, all of length 2, is buildable with its centre at 0.

**Coverage** of leafy diameter-4 trees with at least 3 arms (`dia4cover.out`):

| n | Theorem D | with one appended arm | all such trees |
|---|---|---|---|
| 15 | 36 | 49 | 58 |
| 18 | 87 | 129 | 166 |

The first tree not covered is at n = 11: b = 1, arms 2, 2, 2. The caterpillar-seeded conveyor does build it, so a caterpillar seed is the natural next step.

That diameter-4 trees are graceful is Classical (Hrnčiar–Haviar 2001); Theorem D adds buildability for this sub-family. It was not searched against the literature, so no novelty is claimed.

### 4. Inductive reformulations of Conjecture L (Observations)
- **Hereditary builds.** Every leafy tree on n ≤ 17 has a build in which every intermediate tree is leafy (`orders_F1_17.out`: 82, 140, 269, 486, 939, 1,765 at n = 12..17).
- **Twin receivers.** Every non-leaf vertex of every leafy tree on n ≤ 16 has a removable leaf neighbour in some buildable placement (4,521 vertex orbits at n = 16; `recv2.out`). So, with the twin lemma, adding a leaf at a non-leaf vertex keeps a leafy tree buildable, to n = 16. Every vertex, even a leaf that is its neighbour's only leaf, can receive a leaf in some buildable placement.
- **Label 0.** For n ≤ 16, every non-leaf vertex of a leafy tree, and every leaf with a sibling leaf, sits at label 0 in a buildable placement whose build never uses gap 0 (`anchor0.out`). Only leaves that are their neighbour's only leaf fail (31 orbits at n = 16). The anchored and unrestricted counts agree for n ≤ 15.

### 5. The exact obstacle
Call a vertex **hard** if it has exactly one leaf neighbour and at least two non-leaf neighbours. Let Z* say: every non-leaf vertex, and every leaf with a sibling leaf, carries label 0 in some buildable placement.

**Reduction (Proved, awaiting referees).** Z* holds for all leafy trees on ≤ N vertices iff it holds at their hard vertices. The three non-hard cases each reduce to a smaller leafy tree:
- **R1.** z has at least two leaves: remove one, then put it back by a top insertion.
- **R2.** z has one leaf λ and one non-leaf neighbour y: put y at 0 in T − z − λ, top-insert z, bottom-insert λ, then flip the whole placement.
- **R3.** z is a leaf with a sibling leaf: use T − z with z's neighbour at 0, top-insert z, then flip.

But R1–R3 alone only ever produce caterpillars, so any proof of L along these lines needs a rule for hard vertices. The smallest hard case is the centre of K_{1,3} ⊙ K1 (n = 8).

Deleting the hard vertex's leaf does not help: Z* fails for trees that are leafy except at a leafless z. The smallest case is the middle of P5; there are 29 failing orbits at n = 15 (`zero2.out`).

The conveyor is the only mechanism found that handles a hard vertex: in Theorem D with b = 1 the hard centre stays at 0 while its arms are fed. Its limit is the stride rule — a fed vertex with s children forces s−1 skipped leaves on the other side — and both n = 16 failures run short of skippable leaves.

**Open step.** Show that every leafy tree has a caterpillar seed and a finite sequence of conveyor runs whose strides its leaves can pay for. Two runs suffice up to n = 17; whether a bounded number of runs always suffices is open.

### 6. Dead ends (kept)
- **Twin then sprout** (give p a pendant 2-path by twinning a removable leaf, then hanging a leaf on the twin): **Fails** from n = 5. Smallest: placement `2-3 2-4 1-4 0-4`, leaf 1. At n = 10 it works in only 3,984 of 6,154 cases (`sprout.out`).
- **Only guaranteed receivers** (labels 0 and m, and neighbours of removable leaves): **Fails** at n = 8 for K_{1,3} ⊙ K1, whether or not intermediate trees must stay leafy (`orders_F3.out`, `orders_F4.out`).
- **End plus adjacent-sibling insertions from one edge** give exactly the caterpillars to n = 14 (1,056 = 2^10 + 2^5; `orders_F2.out`). This matches the earlier `leafy/ft.out`.
- **Wrong expectations** (all in `EXPECTED.txt`):
  - I expected twin receivers to fail somewhere; they never did.
  - I expected one conveyor to start missing leafy trees around n ≈ 10; it first misses at 16.
  - I expected dropping end insertions after the conveyor starts to cost a lot; it costs nothing (Lemma E).
  - I expected Theorem D to cover more of the b = 1 cases than it does.

### Literature
- One web search turned up a result attributed to Barrientos: coronas of graceful trees are graceful. I did not verify it, and it says nothing about buildability. Source: [GMN paper](https://emis.univie.ac.at/journals/GMN/yahoo_site_admin/assets/docs/6_GMN-5852-V23N2.293222334.pdf); related: [A new graceful labeling for pendant graphs](https://core.ac.uk/download/191355863.pdf).
- Lemma C is a short consequence of Lemma IC and may be implicit in Hrnčiar–Haviar transfers. I did not check, so no novelty is claimed.

### Files
All in `/home/user/graceful/src/attack2/explore/leafy2/`:
- **Code:** `orders.cpp`, `recv2.cpp`, `zero2.cpp`, `starcorona.cpp`, `conveyor.cpp`, `lib.py` (independent Python toolkit with build sequences and ASCII bracket drawings), `sprout.py`, `look8.py`, `dia4.py`, `dia4conv.py`, `dia4cover.py`, `example.py`, `checklemma.py`, `run.sh`.
- **Notes and outputs:** `EXPECTED.txt` and all the `*.out` files.
- **Do not commit:** the compiled binaries in the directory.
- **Needs from elsewhere:** `run.sh` reads `../leafy/g<n>_shapes.txt`, which `../leafy/run.sh` produces.
- **Cost:** `conveyor 17 k2` takes about 70 s and about 3 GB.
