# Explicit build chains for whole families

**Result.** Three families now have explicit build chains (formula for every step: which vertex, which slot) with a
complete bracket-count argument for all sizes:

1. **Every caterpillar** (so every star and path, every double star D(a,b), and the row-29 family D(a,b) plus a leaf
   on the middle vertex) has a chain of single-leaf inserts, every insert at an **end** slot. D is never needed.
   Conversely, chains whose inserts are all at end slots build exactly the caterpillars.
2. **T(a,b,L)** = D(a,b) through w with a bare path of L edges on w, **L ≡ 0 (mod 3)**, all a, b ≥ 0: a chain of
   single-leaf inserts only.
3. **T(a,b,L) with L ≡ 2 (mod 3)**, all a, b ≥ 0: a chain with exactly min(a,b) two-leaf (D) steps, all other steps single.

**L ≡ 1 (mod 3) is open.** This splits row 34's hard family by L mod 3, and the split matches row 34's exact data:
in `src/peelcore/table_D_ab_L.txt` (a, b ≤ 4, L ≤ 24) every case with L ≡ 0 has smallest seed 2, as family 2
predicts. All cases with seed > 2 have L ≡ 1 or 2; the 20-dot tree D(1,2) with path 14 (seed 12, row 34) now has a
chain with one D step.

Status of 1–3: **Observation** with a complete argument written below, not refereed. The chains were also replayed by
an independent checker (`check.py`, no shared code with the constructions) and by `src/peelreplay/replay.py`.
Literature: caterpillars are classically graceful (Rosa 1967). The lines that family 1 produces are the usual
caterpillar labellings; the new content here is only the explicit insert chain. I did not search the literature on
T(a,b,L); these trees may already be known to be graceful. No novelty is claimed.

Conventions: a line on m dots uses slots 0..m−1, and "bracket" means |slot(u) − slot(v)| for an edge uv. Slots in a
step are in the new line; old dots keep their order. To verify a line, list every bracket length and check that the
list is exactly 1..m−1.

## 1. Caterpillars: end inserts only

**Chain.** Take spine s_1..s_r with degrees d_i ≥ 2 (for r = 1, a star K_{1,d}), and let k_i = d_i − 1. Start with the
line [s_1, y], where y is a leaf of s_1. Then do runs R_1, …, R_r, where run R_i has k_i steps:

* odd i: the new vertex goes on the **top** slot and hangs on the vertex at slot 0;
* even i: the new vertex goes on slot 0 and hangs on the vertex at the top slot.

The last vertex of run R_i is s_{i+1}; every other vertex is a leaf.

**Why it is graceful.** In a graceful line on m dots, putting a new dot at the top and joining it to slot 0 makes a
bracket of length m. The old brackets do not move. Putting it at slot 0 and joining it to the top shifts every old dot
by one, so the old lengths stay the same, and the new bracket again has length m. Either way the lengths go from
1..m−1 to 1..m. During a run the vertex being hung on stays at its end, so a whole run hangs on the same vertex. When
the side switches, the vertex at the opposite end is the last one added, s_{i+1}. So the tree built is the caterpillar
with spine degrees d_1..d_r.

**Converse (end inserts build only caterpillars).** After any end insert, the two end dots are the new vertex v and
its parent t. The next insert therefore hangs on t or on v. So the sequence of distinct parents t_1, t_2, … is a path
(each new parent is a child of the previous one), and every vertex that never becomes a parent is a leaf. The tree is
a caterpillar. This is why the first non-caterpillar (the spider with legs 2, 2, 2 on 7 dots) needs an inner insert.

**Special cases.**
* Star K_{1,d}: one run of d − 1.
* Path P_n: runs of 1 that alternate sides. This gives the zigzag line, with q_{2j} at slot j and q_{2j+1} at slot
  n−1−j, and bracket q_i q_{i+1} of length n−1−i.
* D(a,b): spine A, w, B with runs a, 1, b.
* The row-29 family (leaf L on w): runs a, 2, b.

D is never needed. Which tree first needs D at all is in rows 33 and 37: single inserts fail first at n = 12,
4 of 551 trees (not re-run here).

**Checked:** all spine-degree sequences for 3 ≤ n ≤ 16, 200 random caterpillars with up to 60 spine vertices, and
paths and stars on 50, 100 and 200 dots. That is 16,589 chains, all clean, and 4 replayed by `replay.py`
(`python3 caterpillar.py 16`).

## 2. T(a,b,L), L ≡ 0 (mod 3): single inserts only

The vertices are centres A and B with leaves x_1..x_a and y_1..y_b, the middle vertex w, and the path w–p_1–…–p_L.
Let Q = q_0..q_{M−1} = A, w, p_1, …, p_L, so M = L+2. Write L = 3g − 3, which gives g = (L+3)/3 and M = 3g − 1.

**Chain.**
1. Build the zigzag of Q by end inserts, starting from p_L (family 1, path case). A ends on slot 0 and w on the top
   slot M−1; q_{2j} is on slot j and q_{2j+1} on slot M−1−j.
2. For t = 1..a: insert x_t on slot g, hung on A.
3. Insert B on slot 0, hung on w.
4. For t = 1..b: insert y_t on the top slot, hung on B.

Picture for a=2, b=3, L=3 (final line): `B A p1 x2 x1 p3 p2 w y1 y2 y3`.

**Bracket count for step 2.** After t of the x's, the line reads: q_0, q_2, …, q_{2g−2} on slots 0..g−1; then
x_t..x_1 on slots g..g+t−1; then the rest of the zigzag, shifted right by t. The brackets are:
* x_s, on slot g+t−s, to A on slot 0: lengths g, …, g+t−1.
* q_i q_{i+1} with i ≤ 2g−2 (the 2g−1 brackets whose left end is on slots 0..g−1): these jump over the x block,
  so their lengths are M−1−i+t, which is g+t, …, 3g−2+t.
* q_i q_{i+1} with i ≥ 2g−1 (entirely to the right of the block): M−1−i, which is 1, …, g−1.

Together these are exactly 1..3g−2+t, and the line has M+t = 3g−1+t dots. (Here g ≥ 2 because L ≥ 3, and
2g ≤ M−1, so the left and right halves are as described.)

**Steps 3–4** are end inserts: A–w is the longest bracket, so w is on the top slot. B on slot 0 joined to w is a new
longest bracket. Each y on the top slot joined to B (still on slot 0) is again a new longest bracket.

**Checked:** all a, b ≤ 20 with L ≤ 50, a sparser grid up to L = 120 with a, b ≤ 40, and (a,b,L) = (0,150,101),
(150,3,99). All clean (`python3 tail.py 20 50`). Replayed by `replay.py`: T(2,3,3), T(4,1,6), T(0,5,9).

## 3. T(a,b,L), L ≡ 2 (mod 3): min(a,b) two-leaf steps

Name the stars so that a ≤ b. Q and M are as above, so M = L+2. Write L = 3g − 4, which gives g = (L+4)/3 and
M = 3g − 2.

**Chain.**
1. Build the zigzag of Q as in section 2 (A on slot 0, w on the top).
2. Insert B on slot 0, hung on w (an end insert). Now B is on 0, q_{2j} on slot j+1, q_{2j+1} on slot M−j, and the
   lengths are B–w = M and q_i q_{i+1} = M−1−i.
3. For t = 1..a, one **D step**: x_t on slot g, hung on A, and y_t on slot g+t+1, hung on B (both slots in the new line).
4. For t = a+1..b: insert y_t on the top slot, hung on B (end insert).

Picture for a=3, b=4, L=5: `B A p1 x3 x2 x1 p3 y3 y2 y1 p5 p4 p2 w y4`.

**Bracket count for step 3.** After t D steps the line reads:

> B, q_0, q_2, …, q_{2g−4} (slots 0..g−1) · x_t..x_1 (slots g..g+t−1) · q_{2g−2} (slot g+t) · y_t..y_1 · the rest of the zigzag (shifted by 2t).

The brackets are:
* x_s to A (slot 1): lengths g−1, …, g+t−2.
* y_s to B (slot 0): lengths g+t+1, …, g+2t.
* The two path brackets whose left end is q_{2g−2} (i = 2g−3, 2g−2) jump over the y block only: lengths M−2g+2+t
  and M−2g+1+t, which are g+t and g+t−1.
* Path brackets with i ≤ 2g−4, and B–w, jump over both blocks: M−1−i+2t for i = 0..2g−4, and M+2t. These are
  g+2t+1, …, 3g−2+2t.
* Path brackets with i ≥ 2g−1 jump over neither: lengths 1, …, M−2g, which is 1, …, g−2.

The union is exactly 1..3g−2+2t, on M+1+2t = 3g−1+2t dots. (Here g ≥ 2 because L ≥ 2. Every right-half dot q_{2j+1}
is to the right of both blocks because its index is at most 3g−3 ≤ 4g−5.) Step 4 is end inserts on B, as in
section 2.

**Checked:** the same ranges as section 2, all clean. Replayed by `replay.py`: T(2,2,2), T(5,2,5), T(1,2,14) (the
20-dot seed-12 tree of row 34, one D step), T(3,3,11), T(7,0,8).

## 4. L ≡ 1 (mod 3): what was tried (dead ends)

* **Zigzag of Q without p_L (the L−1 ≡ 0 chain), then p_L.** Putting p_L into the x block on slot g+(a−1)/2 works
  for L = 4 and 7 with a odd, and fails at L = 10 and 13. Searching every single slot, and every way to pair p_L with
  one step as a D step, gives scattered solutions with no visible rule.
* **Zigzag of the full Q, B on slot 0, then (x_t, y_t) D pairs** with block slots g and g+t+δ, in either order. For
  a = b ≤ 4 there is no (g, δ) that works for every a at L = 4, 10, 16. Isolated hits at L = 7 and 13 are not
  periodic. The exhaustive version (`try6.py`, a = 3) finds 36 chains at L = 7 and none at L = 4 or 10.
* **Other zigzag cores** (x_1 A w p…; y_1 B w p…; the longest path p_L…w A x_1), with free L and D steps afterwards:
  none found within the search cap for T(2,2,4), T(2,2,7), T(3,3,10). Here "none" may mean the cap was reached.
* **Data that shows the obstruction:** the caterpillar T' = T − B − Y has a single-insert line with w on an end slot
  for every a when L ≡ 0, only for odd a when L ≡ 1, and never when L ≡ 2 (L ≤ 7, a ≤ 6, `tab.py`; a "no" may be the
  search cap). With D steps allowed, w can be put on an end for most (a, L) (`tabD.py`), but no pattern was
  extracted in time.

L ≡ 1 trees do have chains at small sizes: rows 37 and 38 give all trees on n ≤ 14, plus D(2,2)+7 and D(3,3)+10, 13.
What is missing is a formula.

## 5. Not reached

Spiders in general were not reached. The case covered so far: T(1,1,L) is the spider with legs 2, 2, L, so spiders
(2,2,L) are covered for L ≢ 1 (mod 3) by sections 2–3, and spiders with at most one leg longer than 1 are caterpillars
(section 1).

## Files

| File | What |
|---|---|
| `check.py` | independent chain checker; writes `replay.py` format |
| `caterpillar.py` | section 1 construction and check (`python3 caterpillar.py 16`); writes `caterpillar.chain` |
| `tail.py` | sections 2–3 construction and check (`python3 tail.py 20 50`); writes `tail.chain` |
| `search.py`, `freesearch.py` | exploration only: fixed-order and free-order chain search |
| `fam4explore.py`, `tprime.py`, `tab.py`, `tabD.py`, `rest.py`, `whole.py`, `try2.py`, `try4.py`, `try6.py`, `try7.py` | exploration scripts behind sections 2–4 |

Replay: `python3 tail.py 20 50 && python3 ../peelreplay/replay.py < tail.chain` (likewise `caterpillar.chain`).
The `.chain` files are generated and not committed.
