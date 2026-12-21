# What decides the next move: mining every T2 + N build chain

**What was found.**

1. **The N move is a long-range move, and that is the strongest rule that survives.** Every tree tested has a
   chain of sorted-gap single inserts (T2) and near-miss moves (N) in which every N move puts its two leaves on
   **different parents at tree distance at least 5**: all trees on n ≤ 16 dots (19,320 of 19,320 at 16), and by
   exhaustive search over every start edge 90 random trees, lobsters and spiders at 20 dots, 60 at 25, 60 at 30
   and the 25- to 30-dot spiders of §4. **Observation** (bounds as stated). The pair is never a parent and its new
   child (no such N move exists from any graceful line on m ≤ 12 dots, 8,212,676 N moves at 12) and sibling pairs
   add nothing (T2 plus sibling-only N builds exactly what T2 builds: **Fails** at 12).
2. **"Add both ends of a longest path" looked universal and is not.** Requiring every N pair to be the two ends of a
   longest path of the new tree builds every tree on n ≤ 16, every sampled tree at 20 and 25 dots, every
   random tree and lobster in a 30-dot sample, and S(3,4,5,6,k) for k ≤ 9; it **Fails** at 29 dots on the spider
   S(3,4,5,6,10) (no chain from any of its 28 start edges, exhaustive; a plain T2+N chain exists, and so does one
   with distance ≥ 5). The same spider kills "at most two N moves" (**Fails** at 29; at most one already
   **Fails** at 15 on S(4,4,6)). "Distance at least 6" **Fails** at 25 on S(3,10,11).
3. **Very few N moves are needed, but not boundedly few.** Least number of N moves on any chain: 0 for n ≤ 11; at most
   1 for n ≤ 14 (4, 11, 37 trees need one at 12, 13, 14); at most 2 for n ≤ 16, where only S(4,4,6) and S(4,5,6)
   need two; at least 3 for S(3,4,5,6,10). Long-legged spiders are what drive it up.
4. **The induction gap is visible as one tree.** "For every leaf ℓ of T there is a chain whose last move is a T2
   insert of ℓ" is exactly the statement that would make single inserts an induction step. It holds for every tree
   on n ≤ 12 and **Fails** at 13 for one tree (a vertex with five leaves, §2 row 12). Allowing the last move to be N
   with ℓ as one of its leaves, it holds for all 19,320 trees at 16 (**Observation**, n ≤ 16). Its two-step
   (leaf-adding) form **Fails** at 7 when quantified over all leaves and at 12 when the leaf may be chosen.
5. **X15 has almost no room.** Of its 61,992 graceful lines (up to mirror) only 48 are reachable. Every chain uses
   exactly one N move, always at 11 dots with D = 3, and always pairs the tips of two legs on *opposite* hubs (tree
   distance 10, the diameter). The bottom-band classes of `src/bandfix` force D = 1, which is why they lose it.
6. **Anchor-type statements fail early, and the failures come from reachability.** "Every vertex can be on an end
   slot" **Fails** at 6 for graceful lines in general (the 0-rotatable question; README §5 cites Van Bussel).
   "Every vertex of degree ≥ 3 is on an end slot of some reachable line" holds to 13 and **Fails** at 14 (5 trees),
   though there the vertex *is* on an end slot of some graceful line: only 122 of that tree's 36,552 lines are
   reachable. "Every edge can be the start edge" **Fails** at 13 (3 trees; the bad start is always the pendant
   edge at the tip of a long arm).
7. **At size the capped search is the wall.** Depth-first search with a 10^6-node cap and two start edges builds 20
   of 20 random trees at 30 dots, 1 of 20 at 50 and 0 of 10 at 100. Restricted classes do worse under the cap
   (diametral N: 14 of 20 at 30), but trying every start edge recovers all of those, so the rates measure the
   search. The counterexamples in items 1–2 are from searches that ran to completion, not from caps.

No search-free rule was found. What decides an N move, as far as the data go: the two leaves hang on different,
far-apart vertices (distance ≥ 5 always possible so far); which far-apart pair depends on the line, and the
natural tree-only choice (a diametral pair) breaks at 29 dots. Nothing here is refereed; every number comes from a
command in §7.

---

## 1. The corpus (step 1)

`pairmine NMAX` builds the whole graph: every graceful line (up to mirror) reachable from one edge by T2 and N,
with every move as an edge. Counts agree with `src/bandfix/walk wnim` (1,045,241 graceful lines at 14).

| m | reachable lines | T2 moves into level | N moves into level | trees |
|---|---|---|---|---|
| 12 | 65,547 | 145,411 | 47,743 | 551 |
| 13 | 261,476 | 587,008 | 196,629 | 1,301 |
| 14 | 1,045,241 | 2,374,105 | 804,126 | 3,159 |
| 15 | 4,197,515 | 9,607,713 | 3,290,046 | 7,741 |
| 16 | 16,876,306 | 38,907,553 | 13,404,528 | 19,320 |

Chains are paths in this graph; `pairmine` counts them per line and samples them uniformly per tree (pick a final
line with probability ∝ its chain count, walk back choosing each predecessor ∝ its chain count). The corpus is
4 uniform chains per tree at 14 dots (12,636 chains). `corpus.py` reads it with every vertex named by its final slot.

| quantity (uniform chains, n = 14) | value |
|---|---|
| steps per chain | 11.18 |
| N moves per chain | 0: 4,766; 1: 5,661; 2: 1,953; 3: 243; 4: 13 |
| N pair relation | different parents 95.5%, same parent 4.5%, l2 on l1 0 |
| tree distance l1–l2 | 2: 465, 3: 632, 4: 2,368, 5: 4,114, 6: 1,916, 7: 505, 8+: 348 |
| N pair diametral after the move | 4,829 of 10,348 (47%); diameter growth 0 / 1 / 2: 840 / 2,372 / 1,617 among them |
| both N leaves are leaves of the final tree | 5,994 of 10,348 |
| position of N in the chain | spread over the whole chain, more towards the end (tenths 1..9: 243 … 1,805) |
| shadow size k of N | flat over 1..10 |
| T2 at an end gap (k = 0) | 43,378 of 130,936 (33%) |
| T2 vertex is a leaf of the final tree | 71,304 of 130,936 |

Reading: uniform chains use N freely (62% have at least one) though almost no tree needs it. Nothing in the
per-step data singles out a vertex: T2 grows leaves and inner vertices, at end gaps and inner gaps, in proportions
close to what the tree offers. The one sharp regularity is negative: an N move never hangs the second leaf on the
first.

## 2. Tournament (step 2)

One sentence each, killed by the first counterexample. "Class" statements are tested by `explore MODE N` (the
reachable set of a restricted move class, compared with all trees); "for every" statements by `pairmine` and
`explore A|E`. Expected outcome written before each run, then the result.

| # | statement: every tree has a T2+N chain in which … | expected | result | smallest counterexample |
|---|---|---|---|---|
| 1 | N pairs are always two leaves on one dot (siblings) | fails ~12 | **Fails** n = 12: identical to T2 alone (547 of 551; 1,290 of 1,301 at 13) | the four stuck trees, §3 |
| 2 | N pairs are always a leaf and its child (l2 on l1) | — | **Fails** n = 12: no such N move exists at all (`nochild`, every graceful line m ≤ 12) | same |
| 3 | N pairs always have different parents | holds to 14 | **Observation** n ≤ 16 (19,320 of 19,320); every exhaustive sample in §4 | — |
| 4 | N pairs at tree distance ≥ 5 | — | **Observation** n ≤ 16; exhaustive samples (§4) all found | — |
| 4a | N pairs at tree distance ≥ 6 | — | holds n ≤ 16; **Fails** at 25 (exhaustive) | spider S(3,10,11) |
| 4b | N pairs at tree distance ≥ 7 | — | **Fails** n = 12 (550 of 551) | — |
| 5 | every N pair is a diametral pair of the tree after the move | — | holds n ≤ 16 (19,320 of 19,320) and every sample to 26; **Fails** at 29 (exhaustive) | spider S(3,4,5,6,10); also S(3,4,5,6,11) at 30 |
| 5a | … and at most two N moves | — | holds n ≤ 16; **Fails** at 29 (row 6b) | S(3,4,5,6,10) |
| 5b | … and the diameter grows by 2 (N extends a longest path at both ends) | — | **Fails** n = 14 (3,158 of 3,159) | 0-1 1-2 2-3 3-4 4-5 4-6 3-7 7-8 7-9 0-10 10-11 11-12 12-13 |
| 5c | … and the pair is at distance ≥ 6 | — | **Fails** n = 14 (one tree; 19,317 of 19,320 at 16) | 0-1 1-2 2-3 3-4 3-5 0-6 6-7 7-8 6-9 9-10 0-11 11-12 12-13 |
| 6 | at most c(T) N moves, c = number of branch vertices | — | **Fails** n = 15: S(4,4,6) needs 2 with one branch vertex | 0-1 1-2 2-3 3-4 4-5 1-6 6-7 7-8 8-9 0-10 10-11 11-12 12-13 13-14 |
| 6a | at most one N move | holds to 14 | **Fails** n = 15 (same spider; 7,740 of 7,741) | same |
| 6b | at most two N moves | — | holds n ≤ 16; **Fails** at 29 (exhaustive, every start edge) | S(3,4,5,6,10) |
| 7 | T2-only chain of a subtree, then N moves only | fails ~13 | **Fails** n = 15 (7,740 of 7,741) | 0-1 1-2 2-3 3-4 0-5 5-6 6-7 7-8 0-9 9-10 10-11 10-12 10-13 10-14 |
| 7a | N moves only, then T2 only | fails 12 | **Fails** n = 12 (same as T2 alone) | §3 |
| 8 | one run of free labels at every step (README §11, read in the final line: every insert at a moving cursor) | fails ~9 | **Fails** n = 13 (1,300 of 1,301; 3,156 of 3,159 at 14) | spider S(2,2,8): 0-1 1-2 2-3 3-4 4-5 3-6 6-7 0-8 8-9 9-10 10-11 11-12 |
| 9 | final line has the four longest brackets as a staircase | holds | **Fails** n = 16 (19,319 of 19,320) | 0-1 1-2 2-3 3-4 4-5 4-6 3-7 7-8 7-9 0-10 10-11 11-12 12-13 11-14 14-15 |
| 10 | for every vertex v, a chain ending with v on slot 0 | holds | **Fails** n = 6 (also for all graceful lines; brute force) | 0-1 1-2 1-3 0-4 4-5, v = 0 |
| 10a | … for every leaf v | — | **Fails** n = 7 | 0-1 1-2 1-3 0-4 4-5 0-6 |
| 10b | … for every vertex of degree ≥ 3 | — | **Fails** n = 14 (3,154 of 3,159); n ≤ 13 holds | 0-1 1-2 2-3 3-4 4-5 2-6 6-7 2-8 8-9 0-10 10-11 11-12 12-13, v = 2 |
| 10c | if v is on an end slot of some reachable line, some chain keeps v on an end slot from the first edge on | — | **Observation** n ≤ 13 (anchored-throughout orbits = end-slot orbits, every tree) | — |
| 11 | for every edge e of T, a chain starting from e | — | **Fails** n = 13 (1,298 of 1,301) | 0-1 1-2 2-3 3-4 4-5 4-6 3-7 7-8 0-9 9-10 10-11 11-12, start 7-8 or 11-12 |
| 12 | for every leaf ℓ, a chain whose last move is a T2 insert of ℓ | fails small | **Fails** n = 13 (1,300 of 1,301; 19,319 of 19,320 at 16) | 0-1 1-2 2-3 2-4 2-5 2-6 2-7 1-8 8-9 8-10 0-11 11-12 |
| 12a | for every leaf ℓ, a chain whose last move adds ℓ (T2, or N with ℓ as one leaf) | — | **Observation** n ≤ 16 | — |

Leaf-adding form (`PAIRS=13 pairmine 13`). Write P1(T) for "every vertex u of T admits a T2 leaf in some reachable
line of T" (this is row 12 read one size down: P1 for every tree would make T2 an induction step). The leaf-adding
test asks whether the witness lines carry over: for a tree T′ = T + ℓ and a vertex u′ of T′, is there a reachable
line of T′ whose **last move is the T2 insert of ℓ** and which admits a T2 leaf on u′?

| n (of T′) | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| P1 | 11/11 | 23/23 | 47/47 | 106/106 | 235/235 | 550/551 | 1,300/1,301 |
| two-step, for every leaf ℓ | 10/11 | 22/23 | 43/47 | 101/106 | 226/235 | 537/551 | 1,278/1,301 |
| two-step, some leaf ℓ for each u′ | 11/11 | 23/23 | 47/47 | 106/106 | 235/235 | 549/551 | 1,300/1,301 |

So the witnesses do not carry over for every leaf (**Fails** at 7: 0-1 1-2 1-3 0-4 4-5 0-6), and with the leaf chosen
the two-step form fails only one size before the one-step form does. The anchor hypothesis (rows 10–10c) has the
same character: the end-slot vertex propagates trivially along a chain (an old dot on slot 0 stays on slot 0), so
row 10c holds, but which vertices can get there is decided by reachability, not by the tree.

## 3. The minimal blockers (step 3)

`target "EDGES"` lists every graceful line of one tree, decides which are reachable, and lists the N moves that lie
on chains with the least number of N moves.

**The four stuck trees at 12** (T2 alone builds 547 of 551): edges
`0-1 1-2 2-3 3-4 3-5 1-6 6-7 7-8 0-9 9-10 10-11`, `0-1 1-2 2-3 3-4 3-5 0-6 6-7 7-8 8-9 7-10 10-11`,
`0-1 1-2 2-3 3-4 2-5 5-6 0-7 7-8 8-9 7-10 10-11`, and the spider S(3,3,5) `0-1 1-2 2-3 3-4 1-5 5-6 6-7 0-8 8-9 9-10 10-11`.

| tree | graceful lines | reachable | N moves on optimal chains | relation | l1–l2 distance | D | diametral |
|---|---|---|---|---|---|---|---|
| 1 | 1,936 | 180 | 136 | all different parents | 4–7 | 1–6 | 93 of 136 |
| 2 | 1,820 | 52 | 32 | all different parents | 4–8 | 1–4 | 20 of 32 |
| 3 | 2,880 | 152 | 312 | all different parents | 5–7 | 1–4 | 184 of 312 |
| 4 | 1,632 | 48 | 56 | all different parents | 4–6 | 1–7 | 34 of 56 |

Each needs exactly one N move, which can come early (at 3 dots) or late (at 10). In every one the pair joins two
different branches, and in every one some optimal chain uses a diametral pair.

**X15** (edges `0-8 0-1 1-2 2-3 3-4 3-6 4-5 6-7 8-9 9-10 10-11 10-13 11-12 13-14`; hubs 3 and 10, legs 4-5, 6-7 and
11-12, 13-14). 61,992 graceful lines, 48 reachable, least number of N moves 1. Every N move on every chain:
m = 11, D = 3, k = 7, pairs {5,12}, {5,14}, {7,12}, {7,14}: one leg tip from each hub, at tree distance 10, the
diameter. With N restricted to D = 1 (`MAXD=1 target`, the bottom band of `src/bandfix`) no line is reachable. So
what the successful chains do differently is exactly this: they build both hubs with one leg tip missing on each,
then add the two missing tips together across the whole tree, with a band in row 3 rather than row 1.

## 4. Big cases (step 4)

`bigsearch MODE CAP STARTS` searches one tree depth-first (moves ordered by a stranding score, dead states
memoised) with the moves restricted to a statement. Trees from `gen.py` (random = uniform labelled, spiders 3–6
legs, lobsters, T(a,b,L), caterpillars). Expected before the run: random 30 dots about 70% for plain and diametral,
T2 alone about 10%; 50 dots about 30%; 100 near 0. Results (found of tried; CAP 10^6 nodes per start):

| size | family | plain T2+N | diametral N | T2 only | at most 1 N |
|---|---|---|---|---|---|
| 30 (2 starts) | random | 20/20 | 14/20 | 10/20 | 11/20 |
| | spider | 20/20 | 14/20 | 6/20 | 7/20 |
| | lobster | 19/20 | 7/20 | 6/20 | 9/20 |
| | T(a,b,L) | 14/20 | 13/20 | 16/20 | |
| 50 (2 starts) | random | 1/20 | 0/20 | 0/20 | |
| | spider | 13/20 | 4/20 | 0/20 | |
| | lobster | 2/20 | 0/20 | 0/20 | |
| | T(a,b,L) | 10/20 | 7/20 | 13/20 | |
| 100 (1 start) | random | 0/10 | 0/10 | | |
| | spider | 4/10 | 0/10 | | |

The rows below 30 change when every start edge is tried and the search is allowed to finish. `bigsearch MODE CAP -1`
tries every start edge up to symmetry; when the cap is never reached the answer is exact. It agrees with the
exhaustive `explore` counts where both run (T2 only: 1,290 of 1,301 at 13; at most one N: 7,740 of 7,741 at 15;
diametral N: 7,741 of 7,741 at 15).

| sample (gen.py seed) | diametral N | distance ≥ 6 | distance ≥ 5 | different parents |
|---|---|---|---|---|
| random / lobster / spider, 20 dots, 30 each (99) | 30 / 30 / 30 | 30 / 30 / 30 | | |
| random / lobster / spider, 25 dots, 20 each (98) | 20 / 20 / 20 | 20 / 20 / **19** | spider failure: found | |
| random / lobster, 30 dots, 20 each (37; the rows above) | 20 / 20 | | 20 / 20 | |
| spider, 30 dots, 20 (37) | 17, 1 capped, **2 exhaustive failures** | 17, **3 exhaustive failures** | 20 | 20 |
| random spiders 20 / 23 / 26 dots, 30 each (220, 223, 226) | 30 / 30 / 30 | | | |
| S(3,4,5,6,k), k = 6..11 (25..30 dots) | found k ≤ 9; **no chain** k = 10, 11 | found k = 10 | found k = 10 | found k = 10, 11 |
| S(2,3,4,5,k), k = 5..10; S(3,4,5,k), k = 5..10 | all found | | | |

Counterexamples (exhaustive over every start edge, cap never reached, a plain T2+N chain found for each):

* diametral N: S(3,4,5,6,10), 29 dots, edges `0-1 1-2 2-3 0-4 4-5 5-6 6-7 0-8 … 11-12 0-13 … 17-18 0-19 … 27-28`
  (legs 3, 4, 5, 6, 10 on vertex 0); also S(3,4,5,6,11) at 30. Not claimed smallest; every tree on n ≤ 16 and every
  sample to 26 dots passes.
* at most two N moves: the same S(3,4,5,6,10) (`NBUD=2`).
* distance ≥ 6: S(3,10,11), 25 dots (legs 3, 10, 11), where diametral N and distance ≥ 5 both succeed.

Reading: the two natural tree-only choices of the pair (a diametral pair; a pair at distance ≥ 6) fail on different
spiders, while "different parents" and "distance ≥ 5" survive every decided case. At 50 and 100 dots the capped
search fails for every class, more for restricted classes; those rates measure the search, not the statements.
(Where T2 alone beats plain T2+N under the cap, as for T(a,b,L), the extra N branching is what costs.)

## 5. What survives and what a proof needs (step 5)

**Statement F (far pairs; Observation, all trees n ≤ 16, and every exhaustive sample in §4 up to 30 dots).** Every
tree T has subtrees T₂ ⊂ T₃ ⊂ … = T and graceful lines of them, starting from one edge, such that each step either
adds one leaf by a sorted-gap insert (T2), or adds two leaves a, b at once by the near-miss move N, where the parents
of a and b are different vertices and a, b are at tree distance at least 5.

It is weak as a rule (it forbids only close pairs), and it is the strongest pair rule left standing: every attempt to
say *which* far pair (the diameter, distance ≥ 6) or *how many* N moves (one, two) failed, the last ones only at
25 to 29 dots and only on spiders with several long legs.

What a proof would need:

* **The pair cannot be read off the tree alone.** Diametral pairs work for every tree to 26 dots in the samples and
  then fail on S(3,4,5,6,10). So an N move needs the line: which far pair is placeable depends on where the sorted
  gaps are. An induction would remove two far-apart leaves a, b and needs *if no leaf of T can be the last T2
  insert, then some far pair a, b can be put back by one N move into some reachable line of T − a − b*. Item 4 says
  the first alternative covers all but one tree to 13. The missing lemma is the second, a statement about which lines
  of T − a − b have a sorted gap at distance D from parent(a) and a second gap, crossed by the same brackets plus one
  row-D bracket, at distance D + 2 from parent(b) (bandfix B1/B4).
* **Do not ask for more than reachability gives.** Rows 10–12 show that every "for every vertex / edge / leaf by
  T2" form fails by 13 or 14, and the failures come from how few lines are reachable (X15: 48 of 61,992). Any
  induction hypothesis has to be existential over lines and should not pin a vertex, an edge or a leaf.
* **The number of N moves grows.** At least three for S(3,4,5,6,10). Long-legged spiders are the hard family for
  every rule here, as they are for the README's run and deal rules (§§11–13).
* **Why far pairs, and why never parent and child, is not explained.** The `nochild` observation (an N move never
  hangs l2 on l1, every graceful line m ≤ 12) is the smallest piece and has no argument yet; a picture of why the two
  leaves must be far apart in the tree would be the next thing to look for.

## 6. Dead ends kept

* The diametral rule (row 5) was the best candidate for most of this run: it holds for every tree to 16, for every
  sampled tree to 26 dots, and the capped searches that missed it at 30 were all rescued by trying every start
  edge. It died on S(3,4,5,6,10) at 29. Kept as a warning: a pair rule read from the tree alone can look universal
  for twice the exhaustive range.
* The start edge is a real parameter (row 11), so a rule that starts from a fixed edge must say which.
* The one-run shape (row 8) survives much longer for chains (to 12) than for growth placements (README §11: fails
  at 9), but still dies on a long-legged spider.
* The alphabet worker's four-bracket staircase survives on growth placements to 16 but not on T2+N-reachable lines
  (row 9): the T2+N class is a strict, small subset of graceful lines.

## 7. Commands

```sh
cd src/pairrule
g++ -O2 -o pairmine pairmine.cpp; g++ -O2 -o explore explore.cpp; g++ -O2 -o target target.cpp
g++ -O2 -o bigsearch bigsearch.cpp; g++ -O2 -o nochild nochild.cpp
./pairmine 16                         # §1 table, items 3, 4, 9, 10, 12 (pertree_N.txt per tree); about 7 min, 2 GB
./pairmine 14 14 4 7 corpus14.txt     # corpus; then: python3 corpus.py corpus14.txt
PAIRS=13 ./pairmine 13                # leaf-adding table (PAIRSV=1 lists the failures)
./explore S 13; ./explore C 13; ./explore T 13; ./explore Q 13; ./explore R 15; ./explore P 15; ./explore 1 15
./explore D 16                        # row 3 (about 30 M states)
DIAM=1 ./explore - 16; DIAM=1 ./explore 2 16; DIAM=2 ./explore - 14; DIAM=1 MINDIST=6 ./explore - 16
MINDIST=6 ./explore - 16; MINDIST=5 ./explore - 16; MINDIST=7 ./explore - 12
TREEDUMP=f.txt ./explore MODE N       # dumps the trees reached, to name the missing ones (python3 canon.py STRING)
./explore A 14; ./explore E 13        # anchored_N.txt, startedges_N.txt; python3 leafanchor.py anchored_14.txt
python3 orbits.py 13 pertree_13.txt anchored_13.txt startedges_13.txt; python3 startmiss.py startedges_13.txt STRING
./nochild 12                          # item 2
./target "0-8 0-1 1-2 2-3 3-4 3-6 4-5 6-7 8-9 9-10 10-11 10-13 11-12 13-14"; MAXD=1 ./target "..."   # §3
./runbig.sh 30 20 1000000 2 - M T 1; ./runbig.sh 50 20 1000000 2 - M T; ./runbig.sh 100 10 1000000 1 - M   # §4
python3 gen.py random 20 30 99 | ./bigsearch M 20000000 -1    # exhaustive over start edges (also lobster, spider; 25 dots seed 98)
python3 gen.py spider 30 20 37 | MINDIST=5 ./bigsearch - 3000000 -1   # §4 table; MINDIST=6, mode M, mode D likewise
python3 gen.py spider 26 30 226 | ./bigsearch M 3000000 -1
echo "0-1 1-2 2-3 0-4 4-5 5-6 6-7 0-8 8-9 9-10 10-11 11-12 0-13 13-14 14-15 15-16 16-17 17-18 0-19 19-20 20-21 21-22 22-23 23-24 24-25 25-26 26-27 27-28" > s29.txt
./bigsearch M 3000000 -1 < s29.txt; NBUD=2 ./bigsearch - 20000000 -1 < s29.txt; ./bigsearch - 3000000 1 < s29.txt   # the 29-dot counterexample
```
