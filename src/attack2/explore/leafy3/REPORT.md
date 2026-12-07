<!-- Helper hand-back, saved verbatim by the coordinator. -->

Leafy trees, third pass: three-arm star skeletons are done, and two conveyor runs are not enough in general

**Findings**
1. **Three arms, all parameters.** Every leafy tree whose skeleton is a star with three arms is buildable with at most two conveyor runs. There are explicit rules and written proofs (Proved, awaiting referees).
2. **When one run suffices (three arms).** One run suffices if the smallest arm has at most 2β+1 leaves. The converse also held everywhere I checked.
3. **Ladder lemma** (Proved, awaiting referees). This is the tool behind both results. It also explains the parity effects seen in the data.
4. **Fails: "two runs for every leafy tree."** The leafy2 Observation (two runs suffice up to n = 17) breaks at n = 18. The smallest counterexample is a centre with 1 leaf and four arms of 3 leaves (S1;3,3,3,3). It needs three runs and is buildable with three.
5. **Not done.** Star skeletons with four or more arms are not proved. Everything is in `src/attack2/explore/leafy3/`. Nothing was committed.

Notation: Sβ;s1,…,sk is a centre with β leaves and k arms; arm i has s_i leaves. A run is a word in `a` (feed the left receiver) and `b` (feed the right receiver), as in README §15.

### 1. Star skeletons

**Ladder lemma** (Proved, awaiting referees; `ladder.py`: 12,700 rungs on random buildable placements, 0 failures). Let gap g be usable with length r.
- **After a^x:** for each 0 ≤ i ≤ x, gap g+i is usable with length r+i. Its left receiver is the fed vertex; its right receiver is label g+r+2i−1.
- **After b^y** (the gap is now at g+y): gap g+y−i is usable with length r+i. Its right receiver is the fed vertex; its left receiver is g+y−r−2i.
- *Proof.* The new points sit at labels g..g+x−1, and the one at g+t has bracket [g−r, g+t] of length r+t. Old crossing brackets become lengths r+x..m+x and cross every gap from g to g+x. Old non-crossing brackets lie wholly on one side. So the crossing set at gap g+i is {r+i..m+x}. ∎
- **Picture:** the fed vertex keeps a whole ladder of gaps. Its partner moves outwards two labels per rung. A fed vertex can therefore be paired next only with vertices of the right parity, within a distance equal to its number of children.

**Theorem 3A** (Proved, awaiting referees). Every leafy tree with a three-arm star skeleton, β ≥ 1, is buildable with at most two runs. Two of the builds use a "row seed":
- arm u3 complete: its leaves at labels 0..s3−1, u3 on top;
- centre c = s3;
- then u1 = c+1, one centre leaf at c+2, u2 = c+3, and the remaining β−1 centre leaves above.

The rules:
- **S2R′ (some arm even; make it u1).** Run 1 at gap c+2 (r = 2), word `b a^{s1}`: u2 gets one leaf, the left pointer pops c, and u1 gets all its leaves. Then on u1's ladder take rung i = s1/2, whose right receiver is u2. Run 2 is `b^{s2−1}` at gap c+3+s1/2, r = 2+s1/2.
- **S2R (all arms odd).** Run 1 is `b^{s2}` at gap c+2. On u2's ladder, rung i = (s2−1)/2 has left receiver c+1 = u1. Run 2 is `a^{s1}` at gap c+(s2+5)/2, r = (s2+3)/2.
- **One run when the smallest arm s3 is at most 2β+1:**
  - s3 = 1 and β odd: Theorem D with arms (1, s) and the third arm appended.
  - Otherwise, construction **T3.** Choose d with t3 = β−2d and t3+1 ≤ s3 ≤ d+2t3+1, and set g = min(s3−t3, d+t3+1), j = g+d, c = j+t3+1. The seed is the caterpillar u1–c–u3 with u1 = 0, centre leaves 1..j−1, u3 = j, u3's leaves j+1..j+t3, and s1−t3−1 leaves of u1 above c. Use gap g, r = c−g+1, word `b^z a^{t3+1} b^{s3−t3} a^{s2}` with z = c+1−2g.
  - How T3 works: c is fed first. Its new children join the left queue. After r pops the left pointer reaches one of them, which becomes u2.
  - Every s3 in [2, 2β+1] has a valid d: the intervals [β−2d+1, 2β−3d+1] overlap.

Checks (`threearm.py`): 6,528 three-arm trees with β ≤ 8 and arms ≤ 16, plus S2R and S2R′ alone on 32,768 parameter sets. Every insertion was checked against Lemma IC; 0 failures.

**The one-run criterion is exact in the range checked** (Observation, β ≤ 4, arms ≤ 10, 880 trees, `k3.out`): one run if and only if the smallest arm has at most 2β+1 leaves. Smallest two-run cases: S1;4,4,4 (n = 16), S2;6,6,6, S3;8,8,8, S4;10,10,10.

Worked examples, drawn step by step: `examples.out`.
- S1;4,4,4 by S2R′. The seed is `4-5 4-6 4-7 4-8 3-8 2-8 1-8 0-8`; run 1 is gap 6, `baaaa`; run 2 is gap 9, r = 4, `bbb`. The search found exactly this build independently.
- S1;3,3,3 by T3 in one run: gap 2, r = 3, `baabbaaa`.

**Four or more arms** (open). Observations:
- All star skeletons on n ≤ 22 (1,978 trees, `star_8_22.out`): 1,862 need one run, 112 two, 4 three. None needs more.
- Four arms with β ≤ 2 and arms ≤ 6 (`k4.out`):
  - β = 1: 61 one run, 59 two, 6 three. The three-run set is 3333, 5333, 5533, 5553, 5555 and 6666 (all-odd, or 6666).
  - β = 2: 96 one run, 30 two.
- Not monotone: S1;4,4,4,4 needs two runs but S1;3,3,3,3 needs three.
- The ladder suggests a general scheme: arms fed alternately, each feed extending the partner's reach by its size, with parity fixed by single extra leaves as in S2R′. I did not turn this into a proof.

### 2. What decides the number of runs (all leafy trees, n ≤ 20, `tab12_20.out`)

New tool `cvsearch.cpp`: a depth-first search mapped into the target tree, with exact pruning. It is about 100× faster than leafy2's forward generation and reproduces 937/939 and 1759/1765 exactly. Every witness is replayed independently by `verify.py`.

| n | 0 runs | 1 run | 2 runs | 3 runs |
|---|---|---|---|---|
| 18 | 826 | 2,607 | 12 | 1 (S1;3,3,3,3) |
| 19 | 1,309 | 5,300 | 43 | 0 |
| 20 | 2,135 | 10,856 | 145 | 1 (S1;5,3,3,3) |

None of the requested features separates one run from two:

| Feature | Trees needing ≥ 2 runs (n ≤ 20) |
|---|---|
| Skeleton type | star 39, spider 34, caterpillar 123, other 14 |
| Hard vertices | 0, 1, …, 5 all occur (4 trees with none) |
| Skeleton diameter | 2 to 6 |
| Branch vertices | 1 to 4 |

**Best-fitting rule** (Observation, n ≤ 20, `tab2_12_20.out`). Look at the smallest own-leaf count over skeleton vertices of skeleton degree ≥ 3:
- if it is ≥ 3, one run always suffices (4,226 trees with a branch vertex);
- if it is 2, two runs suffice, and only 5 trees need them; the smallest is S2;2,2,2,2,2 (n = 18);
- if it is 1, 205 of 12,475 trees need two or three runs.

**The two 16-vertex trees:**
- **Star type:** centre with 1 leaf and arms 3, 3, 3, 1. One hard vertex, skeleton diameter 2, one branch vertex.
- **Caterpillar type:** two adjacent hubs, each with 1 leaf; one has arms 3, 3, the other arms 1, 1. Two hard vertices, skeleton diameter 3, two branch vertices.

### 3. Next skeletons

**Corollary 3S** (Proved, awaiting referees, given Theorem 3A and Theorem G). Take a spider skeleton with three legs, two of length 1 and the third an arbitrary path with any positive leaf counts. Such a tree is buildable with two runs plus end insertions:
- build the three-arm tree with u3 as the seed arm; u3 stays on top;
- flip the placement;
- graft the rest of the long leg at u3 by alternating end insertions.

If both short arms have one leaf, use Theorem D with arms (1, 1) and graft the whole leg at c. Check: `spider3.py`, 48,960 spiders, 0 wrong.

**Spider and caterpillar skeletons in general** (Observation, n ≤ 20):
- Spiders: 34 of 14,309 need two runs (`multirun_described.out`). All but one have a centre with one leaf; the other is centre 2 with legs 1-3, 1-3, 1-2.
- Caterpillar skeletons: 123 of 5,583 need two runs. The pattern is two hubs on the spine, each with few own leaves and heavy arms.
- **The precise obstacle:** the graft attaches only a caterpillar, at a vertex that ends at label 0 or the top. A second hub with two or more heavy arms therefore needs its own conveyor windows. I found no rule for scheduling them.

### Dead ends (kept)
- **Fully twinnable coronas.** The coronas K_{1,k} ⊙ K1 (k = 3..7) have no buildable placement in which every non-leaf vertex has a removable leaf. They have only 8, 8, 4, 4, 4 buildable placements. With c at an end and only the arms required: none for any β = 1 star-skeleton tree on n ≤ 15.
  - Observation (n ≤ 12): in every buildable placement of a star-skeleton tree, at most two arms have a removable leaf. So twins can enlarge at most two arms.
  - Also Fails: "the vertices with a removable leaf lie on one path" (smallest counterexample at n = 9).
- **One fed vertex per run** (SINGLE mode): far weaker. S1;1,1,1,1,1 is not built within 6 runs. The run was stopped partway; `single_8_18.out` holds the partial output.
- **T3 then top-up:** works exactly when the free arm is even (`topup.out`, 472/944). That parity is what led to the ladder lemma.
- **Wrong expectations** (recorded in `EXPECTED.txt`): I expected at most two runs up to n = 20 and "β ≥ 2 ⇒ one run" for three arms; both were wrong.

Literature was not searched, so no novelty is claimed. The ladder lemma is a direct strengthening of Lemma C and may be implicit in it.

### Files
Everything is in `/home/user/graceful/src/attack2/explore/leafy3/`; `run.sh` rebuilds every output.
- **Code:** `cvsearch.cpp`, `twinnable.cpp`, `lib3.py`, `gen.py`, `genstar.py`, `gengrid.py`, `verify.py`, `explain.py` (prints runs in queue language), `three.py`, `threearm.py`, `spider3.py`, `ladder.py`, `examples.py`, `tabulate.py`, `tabulate2.py`, `describe.py`, `topup.py`, `topup2.py`, `twinarms.py`, `twinset.py`, `onebyone.py`.
- **Outputs:** `cv12..20.out`, `star_8_22.out`, `k3.out`, `k4.out`, and the other `*.out` files.
- **Do not commit** the compiled binaries `cvsearch` and `twinnable`; they are not in `.gitignore`.
- **Already in git:** some of these working files had been committed by someone else, and I deleted one of them (my scratch file `tmp_ex.out`).
- **Unrelated changes:** modifications to `src/attack2/explore/seeds/part15_*.out` are from another process; I left them alone.
- **README:** not edited. If these results go into §15, the README and evidence numbers need updating in the same commit, per the conventions.
