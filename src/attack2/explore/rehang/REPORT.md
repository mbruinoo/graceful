<!-- Helper hand-back, saved verbatim by the coordinator. -->

Re-hanging one bracket: the limitation sits at the start of the chain

## What was found

1. **The single re-hang is only needed early. After that, clean gap insertions do all the work.**
   - Allow an E=1 step only while the tree has at most 8 vertices, and use only clean gap insertions (E=0) after that. This still builds every tree on n ≤ 16.
   - Every tree on n ≤ 15 needs **at most one** re-hang in its whole chain. At n = 16, 3 trees need two re-hangs under this restriction, both still before 8 vertices.
   - Equivalently: start E=0 chains from *every* labelling of every 8-vertex tree. Clean insertions alone then reach every tree on n ≤ 16.
   - Status: **Observation**, all trees on n ≤ 16.
   - From all 7-vertex labellings this **Fails**: it misses S(6,4,4) and a second tree at n = 15. From all 6-vertex labellings it first fails at n = 14.
   - From K₂ alone, E=0 misses 4, 11, 37, 113, 351 trees at n = 12..16, which is 0.7% rising to 1.8%.
   - So the obstruction is not the shape of the step. It is that K₂ plus clean insertions never produces certain small seed labellings.
   - Since these chains have E ≤ 1 at every step, the bounded-repair conjecture is now an **Observation** for all trees on n ≤ 16 (previously n ≤ 13).

2. **Which re-hang it is does not matter.**
   - I sorted E=1 steps into eight types (menu below). E=0 plus any *one* type reaches every tree on n ≤ 13 (n ≤ 12 for type TP).
   - The most local type is **RS**: one bracket slides one step along its own rail, which is the README's slide. E=0 plus RS reaches every tree on n ≤ 14 (**Observation**; 1,417,842 placements at n = 14, 8.7 min). One tree at n = 14 needs two slides.
   - So the smallest menu is {clean insertion, slide}.

3. **The leaf order does not matter for E ≤ 1 at n ≤ 10, and Fails at n = 11.**
   - Here an "order" is a sequence of shapes K₂ ⊂ … ⊂ T.
   - For n ≤ 10, every order of every tree admits an E ≤ 1 chain.
   - At n = 11, 234 of 235 trees still work in every order. The exception is two 3-leaf hubs joined through a middle vertex that carries a 2-leg. 12 of its 139 orders fail, and all 12 fail at the last step: lengthening the middle vertex's leg from 1 to 2.
   - For E = 0, the order matters from n = 7. At n = 11, 99 trees have failing orders, and the mean fraction of good orders is 0.80.
   - Rule FAR (always peel the leaf farthest from the centre, i.e. build outward from the centre) works with E = 0 for every tree on n ≤ 11, for some tie-break.

4. **There is no "memoryless" induction among these.** I played a game:
   - an adversary names the next leaf;
   - we must answer with an E ≤ 1 step from our current labelling, without knowing the future.
   - With a free adversary we lose by horizon n = 10.
   - With the adversary restricted to any of five peeling rules (FAR, NEAR, KEEPDIAM, SHORTLEG, LONGLEG) we lose by horizon 12. SHORTLEG survives longest: it wins to horizon 11 and loses at 12.
   - So the labelling of T − ℓ must be chosen knowing T. **Fails** for horizon ≥ 10 (free) and ≥ 12 (all five rules).

5. **"Dead" placements never occur in E=0 chains, and this is Proved.**
   - **Twin-leaf lemma (Proved, argument below):** after an E=0 step hangs leaf x on y, the gap beside x on the side away from y is crossed by exactly the brackets longer than x's own. Inserting a cell there hangs another leaf on y.
   - Consequences: every E=0-reachable placement has at least 3 receptor vertices (checked n ≤ 11). Dead placements are 0.9–2.3% of *all* placements (n = 9..11) and 0 of the reachable ones.
   - So "dead" is not what stops E=0 chains.

6. **Who E=0 misses: trees with few leaves and long arms.** Missed / all trees, by number of leaves:

   | leaves | n = 14 | n = 15 | n = 16 |
   |---|---|---|---|
   | 3 | 1/14 | 3/16 | 5/19 |
   | 4 | 15/110 | 20/150 | 42/201 |
   | 5 | 15/377 | 59/616 | 117/978 |
   | 6 | 6/727 | 28/1428 | 133/2679 |
   | 7 | 0 | 3/1972 | 43/4411 |
   | 8 | 0 | 0 | 11/4755 |
   | ≥ 9 | 0 | 0 | 0 |

   - Paths are never missed.
   - Three-leg spiders S(a,b,c) missed for n ≤ 16: S(5,3,3), S(8,2,2), S(6,3,3), S(5,4,3), S(6,4,3), S(10,2,2), S(8,3,3), S(6,4,4), S(9,3,3), S(8,5,2), S(7,5,3), S(7,4,4), S(6,5,4).
   - There is an arithmetic flavour:
     - S(a,2,2) is missed exactly when n is odd, for n = 13 and 15; it is fine at 12, 14 and 16.
     - S(a,3,3) is missed for a = 5, 6, 8, 9 but not for a = 4 or 7.
   - Prediction, not tested: S(12,2,2) missed and S(10,3,3) not, at n = 17.
   - Honest note on the n = 14 prediction you asked for: I computed n = 14 before writing any rule down, so there is no genuine prediction there. I then predicted "missed trees have ≤ (n−2)/2 leaves and max degree ≤ 6" from n ≤ 14; both **Fail** (7 leaves at n = 15, degree 7 at n = 16). The count growth, about ×3 per vertex, held.

7. **Correction to onestep.** onestep's u64 edge masks alias for n ≥ 12 (`1ULL<<pidx` with pidx up to 77). The tree counts it reported are right, but two placement counts are slightly inflated:
   - n = 13, E ≤ 0: 69,276 → 69,270;
   - n = 13, E ≤ 1: 6,942,062 → 6,940,090.

## The two steps in pictures

**E=0 (clean gap insertion).** Open a cell where exactly the longest brackets pass over. They stretch, the freed length d hangs the new leaf.

**RS (E=0 plus one slide).** Example at 6 → 7: P is S(3,1,1) (vertex 1 holds leaves 5, 6 and the leg 1–4–2–3).
- Open cell 4. The brackets over it, of lengths 5, 4, 3, 2, all stretch, and length 2 is freed; the leaf hangs at 4–2.
- The stretched old bracket 2–4 (now 2–5) slides one step right, to 3–6.
- The result is S(4,1,1): the slide turns "new branch at 2" into "leg made longer".
- Q is not reachable by E=0 from K₂.
```
P (6 labels)                     Q (7 labels)
  5  |______________|              6  |_________________|
  4  |___________|  .              5  |______________|  .
  3  |________|  .  .              4  |___________|  .  .
  2  .  |_____|  .  .     -->      3  .  .  |________|  .   <- 2-5 slid to 3-6
  1  .  |__|  .  .  .              2  .  |_____|  .  .  .   <- new leaf 4 on 2
     1  2  3  4  5  6              1  .  |__|  .  .  .  .
                                      1  2  3  4  5  6  7
```

**Twin-leaf lemma, argument.** Let x be the leaf just added, with bracket (y, x) of length d, and say y < x.
- In Q, the brackets of length > d pass strictly over x, and no shorter bracket does.
- Take the gap (x, x+1). The brackets crossing it are: those strictly over x, plus any bracket with its left foot at x. Only the leaf bracket has a foot at x, and it goes left.
- So exactly the top n − d brackets cross the gap: it is clean.
- Insert there: the freed length is d + 1, and the new cell sits at x + 1. So the new leaf hangs at (x+1) − (d+1) = y. The case y > x is symmetric.

## Menu of step types (E=1)

In every type, cell x is inserted and one old bracket e is removed.

- **Cell x is a leaf, and another bracket g appears:**
  - RS: g has e's stretched length and moves 1.
  - RF: same length, pivots over a foot of e.
  - RJ: same length, jumps.
  - TP: g has a different length and shares a foot with e.
  - TJ: g has a different length, no shared foot.
- **Cell x gets two brackets:**
  - SUB: they go to both feet of e (x placed into e).
  - PIV: one goes to a foot of e.
  - JX: neither goes to a foot of e.

On one minimal chain per placement of the 4 hard trees at n = 12, the 278 E=1 steps were:
- by type: TP 124, TJ 52, PIV 29, RJ 28, JX 19, RF 14, RS 12, SUB 0;
- by position: cell inside 229, at an end 49;
- by bracket: inner bracket 232, leaf bracket 46;
- 78 of the 230 one-new-leaf steps are "unfaithful": the new leaf in shape terms is not x.

These shares mostly reflect how common each type is, since any single type suffices.

## Strongest statements the data support

- **Observation (n ≤ 16):** every tree has an E ≤ 1 chain from K₂ in which every E=1 step builds a tree on at most 8 vertices, with at most 2 E=1 steps in total (at most 1 for n ≤ 15).
- **Observation (n ≤ 14):** E=0 plus slide-by-one (RS) suffices.
- **Fails:**
  - E=0 alone: smallest misses at n = 12, e.g. S(5,3,3).
  - E=0 from all 7-vertex seeds: smallest misses at n = 15, e.g. S(6,4,4).
  - Order-independence for E ≤ 1: n = 11, the double-3-hub tree above.
  - Every memoryless game tested: horizon 10 (free adversary), horizon 12 (all five rules).
- **Conjecture (seeded clean insertion):** there is a constant s such that every tree has a labelling reachable by clean gap insertions alone from a labelling of one of its s-vertex subtrees. The data fit s = 8. No literature search was possible (no web access), so I am not claiming this is new.

## What an induction would need, and where it is weakest

- **The rule needed:** for each tree T, choose a leaf ℓ (FAR is the best candidate) and an E=0-extendable labelling of T − ℓ. The E=0 condition is that x is a leaf sitting under exactly the brackets longer than its own. Recurse, and stop at 8 vertices, where everything is finite.
- **Weakest point:** the game results show the labelling chosen for T − ℓ must depend on T, not only on T − ℓ. So the hypothesis cannot be "some labelling of T − ℓ" or any rule tested here. It has to carry information about the future tree. I have no description of that information.
- **The seed size may grow:** the seed needed went 6 → 7 → 8 as n went 13 → 14 → 15. Seed 8 survives n = 16, but n = 17 is beyond the program, so a fixed s is unconfirmed.
- **The arithmetic pattern is unexplained:** the parity of S(a,2,2) and the a mod 3 of S(a,3,3) suggest a number-theoretic obstruction similar to H2 in onestep.

## Cost and limits

- The full E ≤ 1 run at n = 14 did not finish. Level 13 alone took 215–760 s depending on CPU contention, and level 14 needs about 100 CPU-minutes. It was stopped; the E1-until-8 chains supersede it.
- The program packs positions into 4 bits, so n ≤ 16. A first attempt at n = 17 overflowed; it is now refused, and nothing from it was kept.
- n = 15 under RS alone was not reached within the budget.

## Verification

`brute.py` is an independent Python brute force sharing no code with `rehang.cpp`. For n ≤ 9 it matches exactly:
- E ≤ 0 and E ≤ 1 placement and tree counts (694 / 3,928 at n = 9);
- the E0 + RS menu counts (36, 130, 466, 1,766 at n = 6..9).

Tree-shape hashes reproduce the tree counts 1 … 7,741 for n ≤ 15.

## Files

All in `/home/user/graceful/src/attack2/explore/rehang/`. Nothing is committed; binaries and `__pycache__` are removed.

- **Code:**
  - `rehang.cpp`: modes `chain N c [menu]`, `cost`, `orders`, `dead`; env `MISSED`, `SEED`, `E1UNTIL`, `GAMEONLY`, `FAILTREE`. Build with `g++ -O2 -fopenmp`.
  - `brute.py`, `features.py`, `rsexample.py`.
- **Logs:**

  | File | What it holds |
  |---|---|
  | `chainE0_16.txt` | E=0 chains from K₂, with missed-tree lists, n ≤ 16 |
  | `until8_16.txt` | E=1 allowed only up to 8 vertices, n ≤ 16 |
  | `seedE0.txt` | E=0 from all seeds on 6, 7, 8 labels |
  | `menu13.txt` | each single step type, n = 13 |
  | `menuRS14.txt` | E=0 plus RS, n ≤ 14 |
  | `cost12.txt`, `costRS12.txt` | classified E=1 steps with pictures, n = 12 |
  | `orders11.txt` | leaf orders, n ≤ 11 |
  | `game12.txt` | adversary games, horizon 12 |
