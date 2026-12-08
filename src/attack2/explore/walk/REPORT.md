# The walk as a rule: what one conveyor run can build

Directory `src/attack2/explore/walk/`; `run.sh` rebuilds every `.out`; expectations, written before
each computation and marked when wrong, are in `EXPECTED.txt`. Nothing committed.

## 1. A conveyor run is two rulers (Proved, to be refereed; check `check_queue.out`)

*Queue form of Lemma C.* At a usable gap `g` with length `r`, let list L be labels `g−r, …, g−1`
(head `g−r`) and list R be `g+r−1, …, g` (head `g+r−1`). Feeding the L-head ('a') appends the new
point to R and moves R's head on by one; feeding the R-head ('b') does the same with the roles of
L and R swapped. *Proof:* this is Lemma C restated. After a left feed the left receiver stays and the
right receiver becomes old label `g+r−2`. After a right feed the gap moves to `g+1` and the left
receiver becomes `g−r+1`. ∎

*Ruler lemma.* Write the run's word as `a^{a_1} b^{b_1} a^{a_2} b^{b_2} …`, with `a_1 ≥ 0`.
- Let `u_i` be the L-vertex fed in block `a_i`, and `w_t` the R-vertex fed in block `b_t`.
- Set `A_t = a_1+…+a_t` and `B_t = b_1+…+b_t`.
- Then `u_{t+1}` is L-entry `B_t` and `w_t` is R-entry `A_t`, counting from 0.
- Entries below `r` are seed points. Every entry that is not fed in the run is left as a leaf.
- The parent of `w_t` is the `u_i` whose interval `[A_{i−1}, A_i)` contains `A_t − r`. The parent of
  `u_{t+1}` is the `w_i` whose interval `[B_{i−1}, B_i)` contains `B_t − r`.

*Proof:* the head of L advances once per b-move, so `u_{t+1}` is entry `B_t`; likewise `w_t` is
entry `A_t`. The children of `u_i` are appended as R-entries `r+A_{i−1} … r+A_i−1`. ∎

*Picture:* lay the child counts of the L-fed vertices end to end as a ruler and shift a copy by `r`.
Each tick (interval end) falls into the shifted interval of its parent. The two sides decouple.

*Check:* 3000 random words on star seeds were replayed on real placements with Lemma IC checked from
scratch: 0 disagreements. A deliberately wrong shift `r−1` is flagged in 407 of 500, so the test is
not vacuous.

Consequences, by hand:
- A vertex gets two or more inner children in one run only if the vertices fed on its own side shortly
  after it have small child counts.
- With `r = 2` (drawings A and B of `large2`), the next receiver is always the second-to-last child
  just dealt. So **the walk in drawing A is forced**. The skeleton is a path, and the one detour (to
  G) exists only because H has exactly one child.
- In general the fed vertices alternate sides in lockstep. So the groups of inner children dealt on
  the two sides must pair off one-for-one.

## 2. Spiders: the strand rule (Proved, to be refereed)

**Theorem S.** Take a spider with centre `C` carrying `β` leaves, and `k = 2d−1` legs whose lengths are
all `h` or `h+1`.
- Every leg vertex has at least one leaf.
- Order the legs with the longer legs first, and feed slots `σ = 1, 2, …` round robin: slot `σ` is
  leg `((σ−1) mod k)+1`, at depth `⌈σ/k⌉`.
- Let `c_σ` be the number of children of the vertex in slot `σ`.

Suppose some `r` satisfies all of the following:
- **W(r):** for every slot `σ > k`,
  `c_{σ−k+2}+c_{σ−k+4}+…+c_{σ−1} < r ≤ c_{σ−k}+c_{σ−k+2}+…+c_{σ−1}`.
  The sums have `d−1` and `d` terms, taken on the opposite-parity slots between the parent's slot and
  `σ`.
- `Σ_{even σ<k} c_σ < r` and `Σ_{odd σ<k−1} c_σ < r`.
- `β + k ≥ 2r−1`.

Then the spider has a buildable placement with `C` at 0. The build is the star of `C` (by top
insertions), then **one run** at gap `r` with word `b^{c_1} a^{c_2} b^{c_3} …`.

*Proof.* Apply the ruler lemma with `a_1 = 0`, so `C` is L-entry 0 and is never fed.
- First-ring slots sit at seed entries `A_t < r` and `B_t < r` by the second condition. Name them the
  first vertices of the legs. The other `2r−1−k ≤ β` queue labels, and all star labels above `2r−1`,
  are leaves of `C`.
- For `σ > k`, W(r) says exactly that the ruler parent of slot `σ` is slot `σ−k`, the same leg one
  level up. The map `σ ↦ σ−k` is injective, so each leg vertex receives exactly one inner child.
- With the longer legs first, slot `σ+k` exists exactly when the leg continues, so last vertices
  receive none.
- Unnamed entries are leaves.
- Every insertion is legal by Lemma C. ∎

For `h = 1`, W(r) is vacuous and the theorem is exactly **Theorem D**. Theorem S extends it to legs of
any common length (±1).

*Uniform corollary* (`strand_uniform.out`; follows from W(r)). With `s` leaves on every leg vertex,
the rule works iff `s ≥ d−1` and `β ≥ 2s(d−1)`, with `r = (d−1)(s+1)+1`, for every `h ≥ 2`.

| `k` | needs |
|---|---|
| 3 | `s ≥ 1`, `β ≥ 2s` |
| 5 | `s ≥ 2`, `β ≥ 4s` |
| 7 | `s ≥ 3`, `β ≥ 6s` |

The end of the run causes the `s ≥ d−1`: the last round has `s` children instead of `s+1`.

*Checks*
- 400 random spiders with `k = 3…11` legs (`strand_check.out`): W(r) holds for 107, and all 107
  build. No spider without W(r) built under the same rule at any `r`, so W(r) is exact for this rule
  on the sample.
- At n ≈ 50, 100 and 200 (`strand_sizes.out`): 40 of 40 near-condition spiders built at each size
  (45 to 220 vertices).
- Random spiders from `gen.py` satisfy W(r) in 2/40, 0/40 and 0/40 at the same three sizes.

The walls:
- An even number of legs does not work.
- Leg lengths differing by 2 do not work: `(3,3,5)` fails at every `β` (`EXPECTED` E6).
- `β` must be large: the centre's leaves are the spacers in the seed queues.
- Leaf counts must stay in a band, roughly `max/min < d/(d−1)`.

Gracefulness of these spiders-with-leaves was not searched; the buildability is the new part, as for
Theorem D.

## 3. Lobsters (caterpillar skeleton): the lobster rule (Observation)

**Rule L.**
- Let `T_0 … T_{L+1}` be a longest skeleton path. The spine is `S_j = T_j` for `j = 1…L`; the two path
  ends count as pendants of `S_1` and `S_L`.
- Seed: the star of `S_1` (all its neighbours), gap `r`, one run.
- Children dealt to the right list go **spine first**; children dealt to the left list go
  **pendants first**. This is `walk.py` with a two-sided priority.
- `r = 1 + max_j` (total leaves on the pendants of `S_j`).

The resulting walk is `S_j | S_{j+1} |` then the pendants of `S_{j+1}` interleaved with the pendants of
`S_j`, then `S_{j+2} | S_{j+3} | …`.

*Condition*, each part found by tracing a failure through the ruler:
- every `S_j` has the same number `p ≥ 1` of pendants;
- `L` is even when `p ≥ 2`;
- every `S_j` with `j ≥ 2` has at least `r` children;
- `deg S_1 ≥ 2r−1`.

*Observation* (`lobster_cond.out`, `lobster_arb.out`):
- **240 of 240** lobsters drawn to satisfy the condition built (80 each at n = 50, 100, 200; spines up
  to 14, `p ≤ 3`).
- With arbitrary counts (240 trees), the condition implies a build in all 202 cases where it holds.
  14 more build without it: the exact requirement is the window inequalities, and the condition is a
  uniform bound on them.

The bulk argument is the ruler (spine counts `≥ r`, pendant-group totals `< r`) and is written in
`EXPECTED` E8–E11. The two ends, and the parity of `L`, are only checked, so this is not Proved.

The walls:
- **Unequal pendant numbers on consecutive spine vertices break it.** This is forced by lockstep
  pairing: the derivation in E9 shows `|pend(S_a)| = |pend(S_{a+1})|` is necessary for this pattern.
- **Fails** for odd `L` with `p ≥ 2`: `lobster_oddL.out` has 14 of 80, all of them odd `L` with
  `p ≥ 2`. The smallest recorded failures have spine `L = 5` with `p = 2`: T-leaves
  `2,14,9,13,16,13,3`, pendant leaf counts `[2],[1,1],[3,3],[1,3],[1]` on `T_1…T_5`. A second one has
  `p = 3`: T-leaves `2,17,8,12,8,16,1`. In both, no `r` and no variant works.
- With one-sided priorities nothing builds at all: periodic lobsters with `lS, lP ≤ 8` all fail
  (`lobper.out`).

Gracefulness of lobsters is open in general (Bermond's conjecture). Classical partial results include
Morgan (lobsters with a perfect matching) and Ghosh, arXiv:1306.2932 ("pairwise similar" lobsters),
which may overlap this family. Not checked further.

## 4. General skeletons, the depth-first walk, and two passes: break

- **Lazy depth-first walk** (`walk.py`). Star seed at any of the three largest-degree vertices, every
  `r`, every seed size and six priorities: 12 random leafy trees per family and size
  (`sw_*.out`).

  | n | lobster | spider | general |
  |---|---|---|---|
  | 50 | 3 | 1 | 0 |
  | 100 | 1 | 0 | 1 |
  | 200 | 1 | 0 | 0 |

  Every success is a caterpillar (skeleton a path) or a skeleton with at most 5 inner vertices. The
  usual failure is "skip": an inner child is passed over.
- **Two-pass / greedy multi-run** (`multirun.py`). After the first walk, repeatedly take the usable
  gap and side that adds the most vertices (end insertions free). It gets **stuck**, with no usable
  gap whose receiver still needs children:
  - 9 of 10 at n = 50, with 1–5 runs;
  - 32 of 32 at n = 100 and 200, with 1–8 runs.

  The long first run uses up the receivers a mop-up needs. Dead end.
- **Spiders with arbitrary legs and counts:** 0 of 20 at n = 50 by any star-seeded run (`sweep50.out`).

## Reading

- A single run is completely described by two integer sequences and one shift (§1).
- Arbitrary leaf counts are therefore out of reach of any one-run rule: the run needs lockstep
  pairing of sibling groups, and window inequalities on the counts.
- The rules that survive at 200 vertices are the regular ones: Theorem S for spiders, Rule L for
  `p`-regular lobsters.
- Open step suggested: a second run whose seed queue is the first run's ladder (Ladder lemma). The
  greedy version above shows this has to be planned, not taken greedily.

Files: `conv.py` (placement and Lemma IC), `check_queue.py`, `walk.py` (lazy one-run builder, replay
checked), `gen.py`, `sweep.py`, `spider_eq.py`, `strand.py`, `strand_sizes.py`, `lobper.py`,
`lobster2.py`, `multirun.py`, `mtest.py`, `show.py` (worked examples with rails), `lob35.*` (wfind
builds of 35-vertex lobsters, made with `../large2/wfind`).
