<!-- Helper hand-back, saved verbatim by the coordinator. -->

Which vertex can carry label 0

**What was found.** For every tree on n ≤ 15 vertices, a vertex fails to carry 0 only in Van Bussel's exceptional family D′. Our counts match his Tables 1 and 2 exactly. Two short proofs explain the whole family:
- **Leaf-peel lemma:** a leaf carries 0 exactly when its neighbour carries 0 in the tree with that leaf removed.
- **Divisor rule:** a "tent map" argument decides when the centre of the two-star tree D(a,b) carries 0.

Together they give a complete answer for D′, and they reduce Van Bussel's Conjecture 6 to vertices that are not leaves.

On the target statement ("T plus k legs of length 2 at v is graceful for all large k"), no pair was found that nothing covers:
- Pairs where v carries 0 are covered by Corollary 15.5.
- D′ pairs with path length L ≤ 1 are Classical (the trees have diameter ≤ 5).
- D′ pairs with L ≥ 2 are covered only by Observation (n ≤ 13 for the one-gap theorems, n ≤ 16 for the extra-leg route).

**Notation.** Labels run 0..m on a tree with m edges. "v carries c" means some graceful labelling has f(v) = c. Carrying 0 is the same as carrying m (complement f ↦ m − f).
- **D(a,b)** (a ≥ b ≥ 1): a vertex w joined to the centres of two stars K_{1,a} and K_{1,b}. It has m = a+b+2 edges.
- **D′(a,b,L)**: D(a,b) with a path of L ≥ 0 new edges hung at w. Its end is v (v = w when L = 0).

These are Van Bussel's classes D and D′ (Discrete Math. 277 (2004) 193–218). "0-rotatable" = every vertex can carry 0.

## 1. Exhaustive data (task 1)

**1.1 Observation (all trees on n ≤ 15).** Method A, `zero.cpp`:

| n | trees | vertex orbits | orbits that cannot carry 0 | 0-rotatable trees | trees with a bad vertex |
|---|---|---|---|---|---|
| 2–5 | 1, 1, 2, 3 | 1, 2, 4, 9 | 0 | all | 0 |
| 6 | 6 | 20 | 1 | 5 | 1 |
| 7 | 11 | 48 | 1 | 10 | 1 |
| 8 | 23 | 115 | 3 | 20 | 3 |
| 9 | 47 | 286 | 3 | 44 | 3 |
| 10 | 106 | 719 | 4 | 102 | 4 |
| 11 | 235 | 1842 | 5 | 230 | 5 |
| 12 | 551 | 4766 | 9 | 542 | 9 |
| 13 | 1301 | 12486 | 9 | 1292 | 9 |
| 14 | 3159 | 32973 | 14 | 3145 | 14 |
| 15 | 7741 | 87811 | 16 | 7725 | 16 |

- Every tree with a bad vertex has exactly one bad orbit.
- Run times: n = 14 takes 58 s, n = 15 takes 6 min. The n = 16 run did not finish in 82 CPU min and was stopped.

**(a) Agreement with Van Bussel.**
- *Table 2* (trees that are not 0-ubiquitously graceful, n = 6..14): his counts 1, 1, 3, 3, 4, 5, 9, 9, 14 match our last column exactly.
- *Table 1* (no labelling with 0 at the centre, n = 6..18): the L = 0 cases of our search agree for n ≤ 15. The divisor rule of §2 reproduces all 13 of his entries 1, 0, 2, 0, 1, 1, 4, 0, 5, 2, 3, 0, 7 (`python3 dcheck.py`, last line).
- The rule predicts 19 failing pairs at n = 16 and 26 at n = 18, if his Conjecture 6 holds.

**(b) Every failure fits his description (Observation, n ≤ 15).** Each failing pair is the end of some D′(a,b,L) whose D-centre fails the rule of §2.3 (`python3 dcheck.py`). Consequences:
- Every vertex of degree ≥ 3 carries 0.
- The degree-2 vertices that fail are exactly the D-centres.
- The leaves that fail are exactly the D′ ends with L ≥ 1.

The failing (a,b,L) by n:
- 6: (2,1,0)
- 7: (2,1,1)
- 8: (2,1,2), (3,2,0), (4,1,0)
- 9: (2,1,3), (3,2,1), (4,1,1)
- 10: (2,1,4), (3,2,2), (4,1,2), (5,2,0)
- 11: (2,1,5), (3,2,3), (4,1,3), (5,2,1), (7,1,0)
- 12: (2,1,6), (3,2,4), (4,1,4), (5,2,2), (7,1,1), (5,4,0), (6,3,0), (7,2,0), (8,1,0)
- 13 to 15: the same pairs with L one larger, plus these new L = 0 centres:
  - n = 14: (6,5), (7,4), (8,3), (9,2), (10,1)
  - n = 15: (9,3), (11,1)

Explicit edge lists with the vertex are the `FAIL` lines of `zero_2_11.out`, `zero_12_13.out` and `zero_14_15.out`. The smallest is n = 6, edges `0-1 1-2 1-3 0-4 4-5`, vertex 0: the path 2–1–0–4–5 with an extra leaf 3 at vertex 1.

**What the failures have in common.** There is one shape only: two star centres joined through a degree-2 vertex w, plus possibly a pendant path at w. Arithmetic decides which (a,b) fail. For example, every pair fails when m = a+b+2 is prime.

**(c) Cross-checks (three independent methods).**
- **Method A** (`zero.cpp`): an exhaustive search with v pinned at 0, placing lengths m down to 1.
- **Method B** (`zeroglobal.cpp`): generates every graceful labelled tree, one bracket per length, and records the rooted tree seen from label 0. For n ≤ 14 its failing sets are identical to method A's (`python3 compare.py`).
- **Method C** (`brute.py`): all n! permutations on every tree, n ≤ 9. Counts are identical.
- The orbit counts equal the numbers of rooted trees (1, 2, 4, …, 87811).

## 2. Proved statements (task 3)

Status for 2.1–2.7: **Proved**, own arguments, awaiting referees.

**2.1 Lemma (leaf peel).** Let v be a leaf of T with neighbour w. Then v carries 0 in T iff w carries 0 in T − v.
- *Proof (⇒).* The edge of length m must be 0–m, so f(w) = m. Then T − v sits on labels 1..m with lengths 1..m−1. Subtract 1 and complement; w lands on 0.
- *Proof (⇐).* Reverse these steps. ∎
- *Picture.* Lift off the longest bracket 0–m. What remains lies on [1, m] with w at the top end; flip it.
- *Example.* The path a–b–c–d with labels 0, 3, 1, 2. Peeling a gives b, c, d = 3, 1, 2, then 2, 0, 1 after subtracting 1, then 0, 2, 1 after complementing (lengths 2, 1).
- *Data check.* For n ≤ 15, the failing leaf-rooted orbits are exactly the failing orbits on n − 1 vertices with one leaf added (`compare.py`).
- *Attribution.* Folklore-level. Van Bussel's D′ suggests he used it; not checked.

**2.2 Corollaries.**
- **(a) If a leaf carries 0, so does its neighbour.** This is 2.1 plus the classical step "a leaf added at the vertex labelled 0 takes label m". In the example above, b carries 0.
- **(b) Pendant paths.** Suppose v = p_0, …, p_L = w with v a leaf and p_1, …, p_{L−1} of degree 2. Then v carries 0 in T iff w carries 0 in T − {p_0, …, p_{L−1}}.
  - *Picture.* The path zigzags as nested outer brackets 0, m, 1, m−1, …, and the rest sits in the middle window with w at one end.
  - *Example.* Take K_{1,2} with w = 0 and leaves 2, 1, and add w–p_1–v. Then v = 0, p_1 = 4, w = 1, leaves 3, 2 gives lengths 4, 3, 2, 1.

**2.3 Theorem (divisor rule).** Let m = a+b+2. The centre of D(a,b) carries 0 iff:
- some d divides m with d ≤ m/2;
- some j satisfies 0 ≤ j ≤ d−1, with j even when d is odd;
- a or b equals m/d − 2 + j.

*Construction:*
- w = 0, one star centre at m and the other at y = m − d.
- The centre at y gets the leaves Z = {d, 2d, …, y−d} ∪ U, where U is j cells of (y, m): mirror pairs {z, m+y−z}, plus the midpoint when d is even.
- The centre at m gets every other cell of [1, m−1].

*Proof:*
- The edge of length m forces one centre to m. With y the other centre's label and d = m − y, the map φ(z) = m − |y − z| is a bijection from Z onto (Z \ {d}) ∪ {y}.
- d ∈ Z, because d at the centre m would repeat the length y.
- φ is the tent map. Below y it shifts up by d; above y it is a mirror that maps (y, m) to itself.
- The chain starting at d must end at y and can never return from above y. So it is the staircase d, 2d, …, y−d, which forces d | m and d < m/2.
- Every other element of Z lies on a φ-cycle, hence above y. So |Z| = m/d − 2 + j.
- The case y = m/2 is the same with an empty staircase. The converse runs the steps backwards. ∎

*Examples:*
- D(4,3): m = 9, d = 3, y = 6. Centre 9 has leaves 1, 2, 4, 5 (lengths 8, 7, 5, 4). Centre 6 has leaves 3, 7, 8 (lengths 3, 1, 2). The centre edges have lengths 9 and 6.
- D(2,1): m = 5 is prime, so d = 1 and Z ⊇ {1, 2, 3}. That needs at least 3 leaves at one centre, which neither star has.

*Checks:* `python3 drule.py 80` builds and checks 824 labellings with no disagreement. The rule agrees with the search for a+b ≤ 12 and reproduces Van Bussel's Table 1.

*Attribution:* the statement should be Van Bussel's Theorem 3 (**Classical**); we have not compared his exact wording. The tent-map proof is ours and is the same tent map as in README §15.

**2.4 Corollary (complete answer for D′).** The end of D′(a,b,L) carries 0 iff the centre of D(a,b) passes 2.3. This is 2.2(b) plus 2.3.

**2.5 Proposition (reduction of Van Bussel's conjecture).** The following are equivalent:
- **(Z)** every failing pair is a D′ end whose D(a,b) fails 2.3;
- **(Z°)** every failing vertex that is not a leaf is the centre of a D(a,b).

*Proof:* peel leaves with 2.1. ∎ (Z) is a **Conjecture** (Van Bussel's Conjecture 6 at vertex level). Evidence: Observation 1.1(b), n ≤ 15. He proved it for diameter ≤ 4.

**2.6 Proposition (D(a,1) with legs).** D(a,1) plus k legs of length 2 at the centre is graceful for all a, k ≥ 1.
- The labelling of D(a,1): centre 0 with leaves 4..m, centre 1 with leaf 2, and w = 3.
- At cut p = 2 every length crosses and w is at distance 2, which is Theorem P with e = 1.
- Example a = 2, k = 1: edges 5–0, 5–1, 1–4, 0–6, 0–7, 5–3, 3–2 have lengths 5, 4, 3, 6, 7, 2, 1.
- `python3 dprop.py 40 15` checks 600 cases with no failure. This is already implied by the Classical diameter ≤ 5 result; it is kept for the picture.

**2.7 Lemma (one leg plus a path).** Suppose v–p_1–p_2… is a pendant path with v a leaf and deg p_1 = 2, and R = T − {v, p_1} has a graceful labelling with p_2 at label 1. Then v carries 0 in T plus one leg v–x–y.
- *Construction:* v = 0, p_1 = m, x = m−1, y = 1, and R shifted up by 2. The new edges have lengths m, m−1, m−2, m−3, and R gives 1..m−4.
- *Example:* D′(4,1,2) plus a leg, m = 11: v, p_1, x, y = 0, 11, 10, 1; w = 3; centre 9 with leaves 2, 4, 6, 8; centre 7 with leaf 5. All lengths 1..11 appear.
- Corollary 15.5 then hangs k ≥ 2m+6 legs at v.

## 3. Consequence table for the target statement (task 2)

| Pairs (T, v) | Covered by | Range of k | Status |
|---|---|---|---|
| v carries 0 (every pair except D′ ends, n ≤ 15) | Corollary 15.5 | k ≥ 2m+1 | Proved given the labelling; "carries 0" is Observation, n ≤ 15 |
| D′ ends with L = 0 or 1 | The tree with legs has diameter 4 or 5 | all k | **Classical** (Hrnčiar–Haviar 2001) |
| D′ ends with L ≥ 2 | Theorem P from some labelling, or Theorem C with t = 1 | P: k ≥ 1; C: k ≥ 3 | **Observation**: all 35 D′ pairs with n ≤ 13, 17 of them with L ≥ 2 (`covertable.py`) |
| D′ ends, any L | One extra leg makes v carry 0, then Corollary 15.5 | k ≥ 2m+6 | **Observation**: all 84 D′ pairs with n ≤ 16 (`dprime_plus1leg.out`) |
| Covered by none | — | — | none found |

- Theorem P covers 33 of the 35 pairs with n ≤ 13.
- The two exceptions, D′(4,1,2) and D′(7,1,2), have only a clean cut with t = 1 (Theorem C, k ≥ 3).
- The least clean-cut t found over all labellings is at most 3.
- Filler (Theorem F) is not needed for the legs-only statement.
- The route through Lemma 2.7 ("the D′ end carries label 1") **Fails** at D(9,3), n = 15: its centre carries neither 0 nor 1. The other 53 cases checked carry 1; that run was cut at 54 of 133 cases by its time limit (`carry1.out`).

## 4. Dead ends
- **"Caterpillar centres carry 0" is false**: D(a,b) is a caterpillar.
- **No single one-gap labelling covers all of D′**: an α-cut with v at distance 2 is missing for 9 of the 35 pairs, and Theorem P is missing for 2.
- **Peeling the tip of a new leg** just reduces back to the original pair.
- **The "carry label 1" route** fails at D(9,3), as above.
- **The n = 16 exhaustive run** did not finish in 82 CPU minutes.

## 5. Commands (in `src/attack2/explore/zero/`)
```sh
g++ -O2 -o zero zero.cpp && ./zero 2 11 list > zero_2_11.out    # also 12 13, 14 15 (n=15: 6 min); "zero pairs [c]" tests listed pairs
g++ -O2 -o zeroglobal zeroglobal.cpp && ./zeroglobal 1 13       # method B, arguments are m (n = m+1)
python3 brute.py 9; python3 compare.py; python3 dcheck.py
python3 drule.py 80; python3 dprop.py 40 15
g++ -O2 -o cover cover.cpp && python3 dlist.py 6 12 | ./cover > cover_6_12.out; python3 dlist.py 13 13 | ./cover > cover_13.out; python3 covertable.py
python3 dlist.py 6 16 1 | ./zero pairs > dprime_plus1leg.out
python3 dlist1.py 13 6 | ./zero pairs 1 > carry1.out             # stopped after 54 of 133 cases by its time limit
```
`dfam.py` builds D′(a,b,L), and `showlab.py` prints labellings in readable form.
