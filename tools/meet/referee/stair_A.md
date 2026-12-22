# Referee report stair_A: a staircase down to about N/3, then one bracket at a time

**Result.** [§2 of the write-up](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/stairstep/WRITEUP.md) is right at every size. If the brackets longer than λ form a staircase and λ ≤ (N + 4)/3, single jumps take the line to the star, through graceful lines of trees all the way. I found no false step. Two small points are repaired below. Both reductions are complete: Claim E alone, or Claim X alone, would give **Kotzig's conjecture**. Neither would give the Graceful Tree Conjecture. Neither claim is proved, so Kotzig's conjecture stays open.

**Two things to add, both short (argued here, not refereed).** The sort in step 3 can be replaced by seven trades that use only the lengths 1 and 2, which gives a bound of order N³ jumps (§4). Claim X is needed only for the boxes (λ; 1, 2) and (λ; 0, 2) (§6).

Referee stair_A, 22 Dec 2026. Own code, from the definitions, in [`work_stair_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_A). I have not read stair_B.

| claim | verdict |
|---|---|
| §1 setting: λ slots inside, goal gives the next staircase step | GAP REPAIRED (λ = N has no margins; only N ≤ 2) |
| §2 step 1: every inner bracket can be pushed right, and it ends | NO GAP FOUND |
| §2 the result is a word, and every order of the lengths is a tree | NO GAP FOUND |
| §2 step 2: the two-jump trade, both pictures trees and graceful | NO GAP FOUND |
| §2 step 3: k passes the next larger g with 1 .. k − 1 parked between | NO GAP FOUND |
| §2 (a), R ≥ λ: all inner trees joined | NO GAP FOUND |
| §2 (b), R = λ − 1 and L ≥ 1: the goal is reached | NO GAP FOUND (a shorter argument is given in 2.5) |
| §2 consequence for λ ≤ (N + 4)/3, down to the star | NO GAP FOUND |
| bound (N + 4)/3 | exact for the counting step; the *procedure* first breaks just above it (N = 7, λ = 4); the *conclusion* does not break there (§3) |
| "at least k! ways" by-product | NO GAP FOUND |
| §4 Claim E implies Kotzig's conjecture | NO GAP FOUND in the reduction; Claim E itself is open |
| §5 Claim X implies Kotzig's conjecture | GAP REPAIRED (the base box with λ = 0 is not named); Claim X itself is open |

Not refereed: the tables of §3 and §4, the short cast, and §6 of the write-up.

---

## 1. The setting

Brackets N .. λ + 1 in a staircase use one more end slot each, so they join N + 1 − λ outer slots: L = s on the left, R = N − t on the right. The λ slots s .. t are untouched. Gluing the outer slots into O leaves a tree on λ + 1 nodes with one bracket of each length 1 .. λ. A jump is legal inside exactly when it is legal on the whole line, and it never touches the staircase.

*Goal.* Taking λ away loosens exactly its block B. If s is in B, (s, t + 1) hangs it again; if t is in B, (s − 1, t) does. Both have length λ, and both are the two staircase seats for λ. This needs L ≥ 1 and R ≥ 1.

*Repair.* L, R ≥ 1 fails for λ = N. Then λ has only the seat 0-N, which is the staircase seat, so there is nothing to do. Under λ ≤ (N + 4)/3 this happens only for N ≤ 2.

## 2. The theorem, line by line

Slots of M are 0 .. λ − 1, and everything right of them up to λ − 1 + R is O.

**2.1 Push right.** G is a branch, g its bracket, u its largest slot. u + g is larger than every slot of G, so it is not in G. It is at most 2λ − 1, so it is on the line when R ≥ λ. So (u, u + g) has exactly one foot in G and the jump is legal. The old bracket has a foot y in G with y ≤ u, and its left end is at most y. So the left end never drops, and rises by at least 1 unless the bracket stays. Left ends are bounded, so this stops. NO GAP FOUND.

*A count.* A left end starts at −g or later and the final ones are 0 .. λ − 1 in some order. So there are at most λ(λ + 1)/2 + λ(λ − 1)/2 = λ² pushes.

**2.2 Words.** At the end the foot of g in G is u. That foot is the slot that owns g, so each slot v owns a bracket from v to v + f(v), and f uses each length once. Conversely take any order f. v + f(v) ≤ 2λ − 1 is on the line, each slot leads to one further right, so every slot reaches O and there is no loop. That is a tree with lengths 1 .. λ. NO GAP FOUND.

**2.3 The trade.** In a word everything below slot w lies left of w, so w is the largest slot of its branch. Let k sit at v and g > k at v + k ≤ λ − 1.
* *Jump 1, g to (v, v + g).* The branch cut off has largest slot v + k and contains v. v + g > v + k, so v + g is outside. Tree.
* *Jump 2, k to (v + k, v + 2k).* Now v + k hangs on v by k. The part cut off has largest slot v + k, so v + 2k is outside. Tree.
* Both new seats end before v + k + g, the end of a seat already in use. So no new room is needed.

Only one bracket moves each time and it keeps its length, so each picture is graceful. NO GAP FOUND.

**2.4 The sort.** Claim(k): two words with the lengths above k in the same order are joined. Claim(0) is trivial. For k, let g be a neighbour of k among the lengths ≥ k. By Claim(k − 1) the word may be rearranged so that exactly 1 .. k − 1 stand between them. Then they are k slots apart and g > k, so 2.3 trades them, forwards or backwards. The order of the lengths above k is unchanged. So k reaches any place, and Claim(k − 1) finishes. All words are joined, and with 2.1 all inner trees are. This is (a). NO GAP FOUND.

**2.5 One slot less, (b).** The write-up follows the missing seat through each step. That is correct: every seat used in 2.1 to 2.4 ends at 2λ − 2 or earlier, except λ at slot λ − 1, and only a backward trade of λ can bring λ there. NO GAP FOUND. A shorter argument that needs no walk through the steps:

> Add one outer slot on the right, so R = λ. By (a) there is a list of legal jumps from the given inner tree to a word with λ at slot 0. The only seat on the new slot 2λ − 1 is (λ − 1, 2λ − 1), and only λ can take it, because every bracket here has a foot at λ − 1 or lower and length at most λ. If no jump of the list uses that seat, the whole list lives on the old line and ends with slot 0 in B: the goal. Otherwise stop just before the first jump that does. Everything so far is on the old line. That jump is legal, so exactly one of its feet is in B. The foot 2λ − 1 is O, so slot λ − 1 is in B: the goal. ∎

L ≥ 1 is used only to seat λ at (−1, λ − 1) afterwards. For λ = 1 the one inner slot is in B at the start.

**2.6 To the star.** If the larger side has at least λ − 1 slots, (b) makes λ continue the staircase. The next length is λ − 1 and neither side has shrunk, so (b) applies again, down to length 1. A full staircase is joined to the star by single slides ([README, Theorem 3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)); I re-checked that step: if k is the shortest bracket with p(k) ≠ p(k + 1), all shorter ones share its left end, slot p(k) + k − 1 is in its branch, and k slides left by one. NO GAP FOUND.

**2.7 The by-product.** The k free slots with N − k longer brackets joining the other N + 1 − k slots, k of these to the right, are the box of (a). The k! words are k! different fillings. NO GAP FOUND.

## 3. Where (N + 4)/3 is used, and whether it is sharp

It is used once: to make sure that the larger side has λ − 1 slots. The larger side has at least ⌈(N + 1 − λ)/2⌉, and this is at least λ − 1 exactly when N + 1 − λ > 2λ − 4, that is 3λ ≤ N + 4. If 3λ ≥ N + 5, an even split leaves both sides at most λ − 2. So as a condition on λ and N alone it is the best this argument gives.

*The condition behind it is better.* **max(L, R) ≥ λ − 1 is enough, whatever λ is.** I ran this too, up to λ = 91 on 200 nodes. I suggest stating the theorem that way.

*Just above the bound the procedure breaks.* First at N = 7 (8 nodes), λ = 4, L = R = 2:

```
 inner slots 0 1 2 3, outer -2 -1 and 4 5       4: -2~2   3: 0~3   2: 1~3   1: 3~4
 slots 0, 1, 3 own the brackets 3, 2, 1, and these already run to the right
 slot 2 owns 4, to the left. Pushed right it would be 2~6, and slot 6 is not there.   B = {2}: not the goal
```

Three of the 140 inner trees of this box stall like this. With N = 6, λ = 4 nothing stalls.

*The conclusion does not break there.* In every box I listed with both sides below λ − 1, all inner trees are still joined (table in §7). So the bound is sharp for the argument, not known to be sharp for the statement. If Kotzig's conjecture holds, no bound is needed.

## 4. A shorter sort (an addition; argued, not refereed)

Step 3 is correct but its recursion has no good bound on its length. Two short lengths do the whole job. Let 1 2 stand next to each other, and let a, b be any two larger lengths.

```
 1 2 a b  ->  1 b a 2  ->  b 1 a 2  ->  b a 1 2  ->  b 2 1 a  ->  b 1 2 a  ->  2 1 b a  ->  1 2 b a
    length moved past:  2        1           1           2           1           2           1
```

Each arrow is one trade of 2.3: length 1 with its neighbour, or length 2 with the letter two places away. The pair also walks: 1 2 a → 2 1 a → a 1 2. So any two neighbours can be exchanged, and that sorts everything.

* Any two words are joined by at most a constant times λ² trades.
* With the λ² pushes of 2.1, a round costs of order λ² jumps.
* So a line covered by the theorem is of order N³ jumps from the star at most.

2.5 covers the missing seat here too. For λ ≤ 2 there is only one trade to make.

## 5. Claim E gives Kotzig's conjecture

*Claim E: whenever λ sits on e ~ e + λ with e ≥ 1, jumps of brackets shorter than λ bring some slot below e into B.*

1. λ is longer than M, so it has exactly one foot in M. If it is the left foot, call it e; if not, mirror the box, which is a box of the same kind. e + λ is on the line, so R ≥ e + 1.
2. The jumps of Claim E leave λ and the staircase where they are. If e′ < e is now in B, (e′, e′ + λ) has one foot in B and one in O, and is on the line. So λ may jump there, and e drops.
3. After at most λ − 1 rounds e = 0, which is the goal. λ joins the staircase and λ − 1 is next. After length 1 the line is a staircase, joined to the star.
4. Start: N has one seat and N − 1 has two, all staircase seats. So any line enters at λ = N − 2 or later.
5. Jumps can be undone, so any two lines are joined through the star.

NO GAP FOUND. The claim is needed only for λ ≤ N − 2 with both sides at most λ − 2; §2 covers the rest. The remark that (e − d, e) wins when slot e − d is below bracket d ≤ e is also right: e hangs on O by λ itself, so e is not in the branch of d.

## 6. Claim X gives Kotzig's conjecture

*Claim X: in a box with L + R ≥ 2, not L = R = 1, jumps reach a tree that leaves an extreme outer slot unused.* The induction is on total length λ + L + R, then on λ.

* **λ = 0** *(repair: not named in the write-up).* No brackets, one empty tree, joined. The boxes (1; 1, 1) and (1; 0, 1) lead here.
* **(λ; 0, 1).** λ can only be 0 ~ λ. Slot 0 joins O. What is left is (λ − 1; 1, 1), same total, smaller λ.
* **(λ; 1, 1).** λ is on 0 ~ λ or −1 ~ λ − 1. What is left is (λ − 1; 2, 1) or (λ − 1; 1, 2), same total, smaller λ. With every bracket at slot 0, all of M is in B, so λ may jump from one seat to the other. That joins the two kinds.
* **All others.** Trees that leave the right extreme unused are the box (λ; L, R − 1), and on the left (λ; L − 1, R), both with smaller total and still at least one outer slot. If only one side has slots, Claim X sends every tree into one joined kind. If both do, then L + R ≥ 3, so (λ; L − 1, R − 1) still has an outer slot and holds a tree. That tree is of both kinds, so the two are joined, and Claim X sends every tree into one of them.

The box (N; 0, 1) is the whole line with slot N called O. So any two graceful lines are joined. GAP REPAIRED (only the base box).

**Less is needed (an addition; argued, not refereed).** Follow the induction down from (N; 0, 1). It only ever meets these boxes, up to mirror:

```
 (λ;0,1) -> (λ-1;1,1)      (λ;1,1) -> (λ-1;1,2)      (λ;1,2) -> (λ;1,1) and (λ;0,2)      (λ;0,2) -> (λ;0,1)
```

So **Claim X for the two shapes (λ; 1, 2) and (λ; 0, 2), for every λ, already gives Kotzig's conjecture.** I checked both for λ = 2 .. 8, every inner tree: 0 failures.

## 7. Tests

Every jump was tested on the whole line from the definition: one bracket moves, it stays on the slots, and the N brackets join all N + 1 slots without a loop. Push, trade and sort also stop with an error when a step is not set up as claimed.

**Every line whose brackets above ⌊(N + 4)/3⌋ form a staircase, taken jump by jump to the star** ([`ex.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_A/ex.cpp)). For N ≤ 10 the number of lines was confirmed by listing all graceful lines and filtering.

| N | nodes | λ | lines | wrong | most jumps, step 3 as written | most jumps, sort of §4 |
|---|---|---|---|---|---|---|
| 8 | 9 | 4 | 1,504 | 0 | 64 | 102 |
| 10 | 11 | 4 | 9,272 | 0 | 84 | 123 |
| 11 | 12 | 5 | 66,712 | 0 | 149 | 238 |
| 12 | 13 | 5 | 163,140 | 0 | 165 | 250 |
| 13 | 14 | 5 | 374,164 | 0 | 182 | 262 |
| 14 | 15 | 6 | 3,404,348 | 0 | not run | 457 |
| 15 | 16 | 6 | 8,029,440 | 0 | 301 | not run |

N = 1 to 7 and 9 were also run with step 3 as written, 0 wrong.

**Random lines, to the star** ([`rnd.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_A/rnd.cpp)): random outer staircase, inner tree from 40λ random jumps. 0 wrong.

| nodes | lines | λ up to | sort | most jumps for one line |
|---|---|---|---|---|
| 14 / 20 / 26 | 3,000 / 1,000 / 300 | 5 / 7 / 9 | step 3 as written | 163 / 439 / 987 |
| 44 / 65 | 60 / 5 | 15 / 22 | step 3 as written | 6,076 / 20,311 |
| 40 / 100 / 200 | 300 / 20 / 101 | 14 / 34 / 67 | §4 | 5,008 / 66,645 / 553,788 |
| 40 / 100 / 200, λ above the bound, one side ≥ λ − 1 | 300 / 8 / 30 | 19 / 49 / 91 | §4 | 11,311 / 149,362 / 1,299,391 |

At 100 and 200 nodes only the sort of §4 was run; the push and the trade are the write-up's.

**Control.** Letting the program start with one slot too few does produce errors, first at N = 7, λ = 4 ("seat off the line").

**Boxes, every inner tree** ([`box.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_stair_A/box.cpp)). In every box below all trees are joined, Claim E has 0 failures, and Claim X has 0 failures where it is claimed.

| λ | (L, R) |
|---|---|
| 2, 3 | (1,1) (1,2) (0,2); λ = 3 also (2,2) |
| 4 | (0,2) (1,2) (1,3) (1,4) (2,2) |
| 5 | (0,1) (0,2) (0,4) (0,5) (1,2) (1,3) (1,4) (2,2) (2,3) (2,4) (3,3) |
| 6 | (0,2) (1,1) (1,2) (1,5) (2,3) (3,3) (3,4) (4,4) |
| 7 | (0,1) (0,2) (1,1) (1,2) (1,3) (1,6) (2,2) (2,3) (3,3) (5,5) |
| 8 | (0,2) (1,2) |

The largest is (7; 5, 5) with 376,392 trees. I also re-ran the write-up's `word.cpp`: 3,213 trees, 57,030 jumps, 0 bad, as stated.

## 8. What is proved, and what it gives

**Shown (this report finds no remaining gap; the status word Proved needs the second referee).** Take a graceful line of a tree on slots 0..N. Suppose that for some λ the brackets longer than λ form a staircase that leaves at least λ − 1 slots on one side of the inner block; λ ≤ (N + 4)/3 guarantees it. Then moving one bracket at a time, through graceful lines of trees, takes it to the star. So any two such lines are joined.

**For Kotzig's conjecture** (as told in [README §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md); Kotzig's paper has not been opened here):
* It closes the last third of the longest-first route. What remains is every λ ≤ N − 2 with both sides at most λ − 2.
* On its own it settles all lines only up to 6 nodes, since N − 2 ≤ (N + 4)/3 means N ≤ 5. The computed bound in the README (n ≤ 14) goes much further.
* It covers few lines directly: 116 of 164 at 7 nodes, 163,140 of 8,733,628 at 13. The other lines must first be *brought* to such a staircase, and that is the open part.

**For the Graceful Tree Conjecture:** nothing. Every move starts from a graceful line already in hand.
