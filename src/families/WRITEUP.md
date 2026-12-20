# Explicit build chains for whole families

**Result.** Three families now have explicit build chains (formula for every step: which vertex, which slot) with a
complete bracket-count argument for all sizes:

1. **Every caterpillar** (so every star and path, every double star D(a,b), and the row-29 family D(a,b) plus a leaf
   on the middle vertex) has a chain of single-leaf inserts, every insert at an **end** slot. D is never needed.
   Conversely, chains whose inserts are all at end slots build exactly the caterpillars.
2. **T(a,b,L)** = D(a,b) through w with a bare path of L edges on w, **L ≡ 0 (mod 3)**, all a, b ≥ 0: a chain of
   single-leaf inserts only.
3. **T(a,b,L) with L ≡ 2 (mod 3)**, all a, b ≥ 0: a chain with exactly min(a,b) two-leaf (D) steps, all other steps single.

**L ≡ 1 (mod 3) is open except when |a − b| ∈ {0, 2} (section 6, for every L).** This splits row 34's hard family by L mod 3, and the split matches row 34's exact data:
in `src/peelcore/table_D_ab_L.txt` (a, b ≤ 4, L ≤ 24) every case with L ≡ 0 has smallest seed 2, as family 2
predicts. All cases with seed > 2 have L ≡ 1 or 2; the 20-dot tree D(1,2) with path 14 (seed 12, row 34) now has a
chain with one D step.

Status of 1–3: **Observation** with a complete argument written below; sections 1–3 and 6 were refereed on 20 Dec 2026 by tree_A and tree_B, two referees, no gap found (see [`tools/meet/PROOFS.md`](../../tools/meet/PROOFS.md), T6a–T6e; small repairs marked below). *(corrected after referee report, 20 Dec 2026)* The chains were also replayed by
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

For i < r the last vertex of run R_i is s_{i+1}; the last vertex of R_r, and every other vertex, is a leaf. *(corrected after referee report, 20 Dec 2026)*

**Why it is graceful.** In a graceful line on m dots, putting a new dot at the top and joining it to slot 0 makes a
bracket of length m. The old brackets do not move. Putting it at slot 0 and joining it to the top shifts every old dot
by one, so the old lengths stay the same, and the new bracket again has length m. Either way the lengths go from
1..m−1 to 1..m. During a run the vertex being hung on stays at its end, so a whole run hangs on the same vertex. When
the side switches, the vertex at the opposite end is the last one added, s_{i+1}. So the tree built is the caterpillar
with spine degrees d_1..d_r.

**Converse (end inserts build only caterpillars).** After any end insert, the two end dots are the new vertex v and
its parent t. (Reason: the new line has a bracket of the new top length, which must join slot 0 to the top slot; the
new dot v is a leaf on an end slot, so by the corollary of the bracket rule its bracket is that longest one, and its
parent sits on the other end.) *(corrected after referee report, 20 Dec 2026)* Here "inserts" means single inserts: a two-leaf step with both new dots on
end slots is impossible, because the longest bracket would join the two new leaves. The next insert therefore hangs on t or on v. So the sequence of distinct parents t_1, t_2, … is a path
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

Together these are exactly 1..3g−2+t, and the line has M+t = 3g−1+t dots. (Here g ≥ 2 when L ≥ 3, and
2g ≤ M−1, so the left and right halves are as described. L = 0 (g = 1) is also covered: the same count works with
the last range empty, and T(a,b,0) is a caterpillar anyway; the earlier text said "g ≥ 2 because L ≥ 3" and so
silently left out L = 0. *(corrected after referee report, 20 Dec 2026)* If building the zigzag from p_L lands A on the top slot rather than slot 0,
mirror the whole chain; nothing else changes.)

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
is to the right of both blocks: q_{2j+1} sits on slot M − j, which is at least 3g/2 and so at least g + 1 for g ≥ 2.
*(corrected after referee report, 20 Dec 2026)* The earlier reason, "its index is at most 3g−3 ≤ 4g−5", was obscure.) Step 4 is end inserts on B, as in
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

## 6. L ≡ 1 (mod 3): the cases |a − b| ∈ {0, 2}, by nesting the stars inside the path

**Result.** For a = b and for |a − b| = 2, T(a,b,L) has an explicit chain for **every** L ≥ 0 (so for L ≡ 1 too),
with a D steps when a = b and min(a,b)+1 D steps when |a − b| = 2. The idea is different from sections 2–3: the
stars are not slid into an inner slot of the path zigzag; instead the double star D(a,b) is built first on a line
with **w on an end slot**, and the path is then grown off w by alternating end inserts (section 1). Together with
sections 2–3 and caterpillars (min(a,b) = 0), what stays open is **L ≡ 1 (mod 3) with a, b ≥ 1 and |a − b| odd or
≥ 4**; smallest open triple (1, 2, 1). Status: **Observation** with a complete written argument below, not
refereed. Attribution: found in this session by exact search under a fixed core (see "How it was found"); the path
extension off a vertex on an end slot is the caterpillar end-insert step of section 1, in the spirit of the classical
results that a path may be attached at a vertex labelled 0 (not checked against the literature; no novelty claimed).

**Nesting lemma.** Let S be a graceful line on k dots of a tree containing w, with w on slot 0. Put p_1 on the top
slot hung on w, then p_2 on slot 0 hung on p_1, p_3 on the top hung on p_2, and so on. Each step is an end insert
whose new bracket joins the two ends, so it is the new longest length and the old lengths do not change (section 1).
So the tree S + path w–p_1–…–p_L has a graceful line for every L, and a chain if S has one in which w stays on an end.
(Referee tree_B: it is enough that w is on an end in S's final line; "stays on an end" asks for more than is needed.
*(corrected after referee report, 20 Dec 2026)*)
(Read backwards: in the final line every path bracket passes over the whole block S, which sits in the middle of
the zigzag, adjacent to p_1.)

**Case a = b.** Start with the line [w, A]. Insert B on slot 1 (line w B A). For t = 1..a, one D step: x_t on slot 1
(hung on A) and y_t on slot t+2 (hung on B). After t steps the line is

> w · x_t … x_1 · B · y_t … y_1 · A  (slots 0, 1..t, t+1, t+2..2t+1, 2t+2).

*(corrected after referee report, 20 Dec 2026)*: the display used to read y_1 … y_t; inserting y_t on slot t+2 puts it next to B, so the order is
y_t … y_1. The leaves are interchangeable and the lengths below are unaffected.

Brackets: B–y on 1..t; w–B = t+1; A–x on (2t+2) − (1..t) = t+2..2t+1; w–A = 2t+2. That is exactly 1..2t+2 on
2t+3 dots.

**Case b = a+2** (for a = b+2 swap the names A and B). Start with [w, B]. Insert A on slot 1 (w A B: lengths 1, 2).
One D step: y_1 on slot 1 and y_2 on slot 3 (w y A y B: lengths w–A 2, w–B 4, B–y 3 and 1). For t = 1..a, one D step:
y_{t+2} on slot 1 and x_t on slot 2. After t steps the line is

> w · (y x)^t · y · A · y · B  (2t+5 dots; w on 0, B on top 2t+4, A on 2t+2).

Brackets: w–B = 2t+4; w–A = 2t+2; B to the y on slot 2t+3: 1; B to the y's on the odd slots 1, 3, …, 2t+1:
2t+3, …, 3 (all odd lengths 3..2t+3); A to the x's on the even slots 2, …, 2t: 2t, …, 2 (all even lengths 2..2t).
Together 1..2t+4.

Then the nesting lemma adds the path. Picture for a = b = 2, L = 4 (final line): `p4 p2 w x x B y y A p1 p3`.

**Checked:** all a, b ≤ 20 with |a − b| ∈ {0, 2} and 0 ≤ L ≤ 50 (3,009 chains), plus a sparse grid a ≤ 39, L up to
301 (924 chains); every step graceful by `check.py` (`python3 endblock.py 20 50`). Replayed by `replay.py`:
T(2,2,4), T(3,3,7), T(1,3,4), T(4,2,10), T(0,2,13), T(5,5,1).

**How it was found.** Exact search (`chainsearch.cpp`, all L and D steps, interchangeable leaves taken in order,
dead-state memo) starting from a fixed zigzag core and adding the rest freely. Core A, w, p_1..p_L (the core of
sections 2–3): no chain at L = 4 for a = b = 1, 2, 3 nor at L = 10 for a = b = 2, 3; chains at L = 7 (the dead end of section 4 again). Core
p_L, …, p_1, w, A (reversed, so that w and A meet in the middle): chains for a = b = 2, 3 at L = 4, 7, 10 and for
(a, b) = (1,3), (2,4), (3,1) at L = 4, 7, 10, 13, none for (1,2), (2,3), (1,4), (2,1), (3,2), (4,1). The chains found
all keep the star part as one block in the middle, which is the nesting lemma.

**Where the nesting route ends (data).**
* Lines of D(a,b) with w on slot 0 (exact, `wend.py 11`, a, b ≤ 11): for a, b ≥ 1 they exist for every pair with
  a ≡ b (mod 2) except (1,7), (1,11), (3,9) and mirrors, and for a few pairs with a − b odd: (1,6), (3,4), (3,10),
  (5,8) and mirrors (with a = 0 always). No pattern extracted beyond |a − b| ≤ 2.
* A line is not enough: the chain must keep w on an end. With w pinned at slot 0, the main session's builder
  (`zb_live.cpp` on `claude/gallant-cray-edbmih`, moves L and D, 3 s cap per tree, 1 ≤ a ≤ b ≤ 12): built for 23
  same-parity pairs, including (1,9), (2,12), (3,11), (4,12); undecided at the cap for most pairs from about 15 dots
  on. For a − b odd it built **none**; exhausted (no pinned chain exists) for (1,2), (1,4), (1,6), (2,3), (2,5),
  (2,7), (3,4), (3,6), (4,5), undecided for the rest. So (1,6) and (3,4) have a line with w on the end but no chain
  keeping it there, and for |a − b| odd the stars cannot be built as one block at the inner end of the path zigzag.
* Exact search with core p_L..p_1 or p_L..p_2 (the star part plus one or two path vertices free) finds no chain for
  (a, b) = (1,2), (2,3), (1,4), (3,4), (2,5) at L = 4, 7, 10 (the node counts do not depend on L, as the lemma
  predicts). So the odd-difference case seems to need the stars split across the zigzag, as in section 3; not tried in time.
* Two split attempts for b = a+1 (dead ends, exact search over all slots of the two-leaf steps):
  (i) zigzag of y_0, B, w, p_1..p_L, then A, then a steps (x_t, y_t), the remaining y's at slot 0 (end inserts on B
  at the top): with A on slot top−1 (always graceful) the steps exist for a = 1 only at L = 1, 7, 13, 22 among
  L ≡ 1 up to 25; with A on any slot, at L = 7, 10, 13, 16, 22, 25 but not 4, 19 (`chainsearch.cpp` core
  y,B,w,p1..; scratch scripts). (ii) B, zigzag(A, w, p_1..p_L), y_0 (B on slot 0 hung on w, y_0 on the top hung on
  B), then a steps (x_t, y_t): solutions only at L = 1, 7, 13 (a = 1, 2, 3; none at L = 4, 10, 16, 19, 25, 31 for
  a = 1) (`python3 oddcore.py 1 1,4,7,10,13,16,19`). Both are sporadic in L; no rule.
* So for L ≡ 1 (mod 3) the open cases are a, b ≥ 1 with |a − b| odd or |a − b| ≥ 4. Inside |a − b| ≥ 4 with a ≡ b
  (mod 2), the pinned builder above gives chains for each pair it built (e.g. (1,5), (2,6), (1,9)), hence chains for
  T(a,b,L) at every L by the nesting lemma, but no written formula.

## 5. Not reached

Spiders in general were not reached. The case covered so far: T(1,1,L) is the spider with legs 2, 2, L, so spiders
(2,2,L) are covered for L ≢ 1 (mod 3) by sections 2–3, and spiders with at most one leg longer than 1 are caterpillars
(section 1).

## Files

| File | What |
|---|---|
| `check.py` | independent chain checker; writes `replay.py` format |
| `endblock.py` | section 6 construction and check (`python3 endblock.py 20 50`); writes `endblock.chain` |
| `chainsearch.cpp` | section 6 exploration: exact L/D chain search, optionally from a fixed zigzag core |
| `oddcore.py` | section 6 dead end (ii): two-leaf steps after B, zigzag, y_0 |
| `wend.py` | section 6 data: which D(a,b) have a graceful line with w on slot 0 (`python3 wend.py 11`, about 2.5 min) |
| `caterpillar.py` | section 1 construction and check (`python3 caterpillar.py 16`); writes `caterpillar.chain` |
| `tail.py` | sections 2–3 construction and check (`python3 tail.py 20 50`); writes `tail.chain` |
| `search.py`, `freesearch.py` | exploration only: fixed-order and free-order chain search |
| `fam4explore.py`, `tprime.py`, `tab.py`, `tabD.py`, `rest.py`, `whole.py`, `try2.py`, `try4.py`, `try6.py`, `try7.py` | exploration scripts behind sections 2–4 |

Replay: `python3 tail.py 20 50 && python3 ../peelreplay/replay.py < tail.chain` (likewise `caterpillar.chain`).
The `.chain` files are generated and not committed.
