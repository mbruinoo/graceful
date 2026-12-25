# Referee A: A′ with slope 0.26

**Verdict: stands. No gap, no counterexample, no repair needed.** The slope 0.26 holds at every size by the argument of SLOPE.md: my own programs close the whole base (17 to 84 nodes) and the Tail Lemma, and the hand part from 85 nodes on is right line by line.

| Item | Verdict |
|---|---|
| Hand part, 85 nodes on: every inequality whose sizes changed (§1) | **holds**, no repair |
| Tail Lemma, 28 to 35 nodes (§2) | **holds**: 13,305,134 allowed demands, 0 open; the writer's number |
| 17 to 38 nodes, q ≥ 4, every word (§3) | **holds**: 0 open |
| 39 to 84 nodes, q ≥ μ(n), every word (§3) | **holds**: 0 open |
| Kinds C, Z, E, 27 to 84 nodes | **holds**: 1,782 allowed demands, 1 searched, 0 open |
| q = 3 fails for exactly seven words at 17 to 25 nodes | **holds**, by complete search: 17, 19, 20, 21, 23, 24, 25 nodes |
| The text followed literally, 85 to 300 nodes (§4) | **holds**: 0 failures, 0 wrong labellings |

This is referee A only. Reader B is still to come, so A′-26 stays a **Conjecture** until then. Read: [`SLOPE.md`](../../../src/catpos/SLOPE.md) and [`aprime_24dec.md`](../../../notes/proofs/aprime_24dec.md). My programs are in [`slope_A/`](slope_A/), written from these two texts; I opened no program of the writer or of the earlier readers. μ(n) = ⌊26n/100⌋ − 3; notation as in aprime.

## 1. The hand part, line by line

*Thresholds.* With s = 0.26:

| | needed | least value | |
|---|---|---|---|
| (M1) μ(a + b) ≥ μ(a) + μ(b) + 3 | all a, b | rounding down is superadditive | holds |
| (M2) Q − μ(m) ≥ 3 for Q ≥ (m − 1)/3 | m ≥ 27 | 0.0733m + 2.67 = 4.65 at 27 | holds |
| (M3) P − 7 ≥ μ(m) for P ≥ (m − 1)/2 | m ≥ 27 | 0.24m − 4.5 ≥ 0 from 19 on | holds |
| (M4) μ(27) = 4, μ(85) = 19 | | 7.02 and 22.1, rounded down; μ(84) = 18 | holds, and 85 is the first size that works |

*Case 1 (y has at least 29 nodes).*

* **Size of x.** Kinds A and E: G_x ≥ 18, so |x| ≥ 26.5, so 27. This is where 85 is needed, with nothing to spare. Kinds C and Z: G_x ≥ 17, so x = 1^i or 0 1^i with i ≥ 16, at least 32 nodes. After T1 with c = 0: x′ = 1^(q−1), at least 36 nodes. Family F: x″ = 1^(q−2), at least 34. T3: x′ keeps q − 1 ≥ 18 nodes on G and has one of the same three shapes.
* **Size of y.** Only T1 with c = 1 takes something from y: one leafed step, 2 nodes, so 27 are left. That is why the limit is 29. It is sharp.
* **Two values of d.** Main cut: P − μ − μ ≥ q − c − μ(n) + 3 ≥ 2. T1, both forms: P = q − 1, so ≥ 2. F: q − 2 − (μ − 1) − μ ≥ 2. T3 with x = 0 1^k: P ≥ q − 2, threshold of kind Z, ≥ 2. At q = μ(n) each bound is exactly 2: no slack, and none needed.
* **Not extreme.** The least threshold is 3 (kinds C, Z at 27 to 30 nodes), and by (M2) two values above it still leave one place to the end. So z and u are off places 0 and last, as §2 of aprime needs.
* **Kinds.** Every piece is of kind A, C, Z or E at 27 nodes or more. y″ read backwards in F is 1^j 0 1 with first step on 2: kind E. p = 2 never meets T1, which needs p = 1.

*Case 2 (y₀ has at most 28 nodes).* Cut k leaves 28 or 29 nodes, cut k − 1 up to 31. The largest pieces:

| move | y before | y after | in the Tail Lemma? |
|---|---|---|---|
| none | 28 to 31 | – | every word to 32 |
| T1 | to 31 | to 32 | every word to 32 |
| T1 twice, y = 1^j | even, to 30 | 1 0 1^j, to 33 | steps 5 to L − 2 leafed: yes |
| T2, y = 0 1^j | odd, to 31 | ∗ ∗ 0 1^j, to 35 | yes |
| T2, then T1 | odd, to 31 | ∗ 0 1^j, to 33 | yes |
| T3, y = 1^j 0 0 | even, to 30 | 1^(j+2) 0 0, to 34 | yes |

* |x| ≥ 85 − 35 = 50, so (M3) applies after every move. P ≥ (|x| − 1)/2 was checked again for each move: T2 takes 1 or 2 nodes from z's side and at least 2 or 3 in all; T3 and T1 leave a run whose sides differ by at most 1.
* The Tail Lemma's d = 1 to 6 is never extreme: sides have at least 9 nodes.
* "No two-level statement is needed" is right: pieces are asked for μ of their own size, from 27 nodes on, and the base proves that μ from 27 nodes on.

*Nothing else in §5 of aprime uses a size.*

## 2. The Tail Lemma

[`tails.cpp`](slope_A/tails.cpp): my tables, and a search for what they lack. Every word at 28 to 32 nodes, and at 33 to 35 the words with steps 5 to L − 2 leafed; every place t; both parities; d from 1 to 6.

| nodes | words | allowed | excluded | searched | open |
|---|---|---|---|---|---|
| 28 | 34,729 | 980,372 | 16 | 0 | 0 |
| 29 | 50,897 | 1,488,169 | 29 | 0 | 0 |
| 30 | 74,594 | 2,254,967 | 17 | 1,188 | 0 |
| 31 | 109,322 | 3,414,096 | 30 | 1,743 | 0 |
| 32 | 160,220 | 5,164,964 | 18 | 2,421 | 0 |
| 33, 34, 35 | 26 each | 825; 865; 876 | 33; 19; 34 | 0 | 0 |

Also tested: whether such a demand is allowed depends on d only through its parity.

## 3. The base

**My reduction.** Three things differ from the writer's.

1. *Tables to 42 nodes instead of 32* ([`tables.cpp`](slope_A/tables.cpp)): every word, every pair of places. Complete search to 14 nodes, then the joining rule over every cut, then a search for each demand that is still missing. So 17 to 42 nodes are plain enumeration, with no walk and no merging of words.
2. *Reading from both ends* ([`walk.cpp`](slope_A/walk.cpp)), 43 to 84 nodes. Words are read as real words, never merged into types. A cut before an unread rest counts only if it works for every word of that size, sides and end letters that has a bare step among steps 3 to L − 2. Such words are never excluded by parity. The other rests, at most 16 shapes a size, are written out and tested one by one with the parity rule.
3. *A slightly stronger statement carried along:* q ≥ 7 at 43 and 44 nodes, q ≥ 8 at 45 to 48. This costs 1.4 million more labellings at 43 to 48 nodes, and leaves 13 demands at 58 to 80 nodes; with the plain μ, 60 nodes alone leaves 4.1 million.

| nodes | allowed demands | not by one cut | open |
|---|---|---|---|
| 17 to 38, q ≥ 4 | 31,666,265 at 37; 48,001,421 at 38 | 3,008,358, nearly all at 34 to 38 | 0 |
| 39 to 42, q ≥ μ(n) | 58,712,717; 89,453,636; 136,107,140; 206,796,394 | 0; 1; 0; 0 | 0 |
| 43 to 57 | not counted (words are not listed) | 96,027 (43); 361,389 (44); 170,838 (46); 370,209 (47); 792,929 (48); 277,095 (53); none at the other sizes | 0 (all 2,068,487 labelled) |
| 58 to 80 | the same | 13: 60 (2), 61 (7), 65, 67, 73, 75 | 0 |
| 81 to 84 | the same | 1, at 83 nodes | 0 |

The five at 65, 67, 73, 75 and 83 nodes are family F. The one at 83 is the writer's too.

**Every labelling found by search is tested from the definition** (`verify` in [`ref.h`](slope_A/ref.h): lists of places and sums, no masks). Masks in my programs hold places of one side, never sums: 32 bits in tables (sides to 28), 128 bits above. A piece "met" by joins alone is not built each time; the joins were compared with complete search at 2 to 14 nodes (0 wrong), and §4 builds and tests real labellings.

**Checks of the walk.**
* Against plain enumeration at 39, 40 and 41 nodes, with tables cut down to 35 nodes so that it has something to miss: 10.7 million words, 284 million allowed demands. 0, 4,685 and 20,382 left; the same lists, word for word.
* 1,080,000 random full words at 45 to 80 nodes, 40 million allowed demands: 736 without a cut, all in the walk's list.

**Compared with the writer, after mine was finished.** Words and allowed demands are equal at 33 to 36, at 39 and 40 together, and at 42 nodes. All 11,654,646 demands of `left26.txt.gz` are allowed demands of the statement by my parity rule. Our leftover lists differ, as they must: they depend on the reduction.

## 4. The text followed literally

* [`recipe.py`](slope_A/recipe.py) makes the cut the text names, and tests each size, kind, inequality and parity by the definitions, also (∗) and "T2 cannot hold at the main cut". Words: every pair of 13 ends with a leafed middle and at most one break 0 or 0 0 anywhere, words with two inner breaks, and random words. Every place q to 101 nodes; 12 random demands a word above. **4,534,921 demands** at 85 to 90, 100, 101, 110 to 113, 150, 151, 200, 299 and 300 nodes: **0 failures**. Every branch occurs, F and "T2 then T1" too.
* [`build.py`](slope_A/build.py) carries the induction out down to pieces below 85 nodes, searches those, joins, and tests the whole labelling from the definition: **12,070 labellings** at 85 to 300 nodes, 820 of them from the rare branches. **0 wrong, 0 not built.**

## 5. Remarks for reader B

* The constants are tight in three places at once: q ≥ 19 (so n ≥ 85), y with 29 nodes, and exactly 2 values of d. A slip of one anywhere would break the text. I found none.
* In SLOPE.md §1 the row "|y| ≥ 29" should name the move: T1 with c = 1. Wording only.
* In aprime §5.2, "P ≥ |x|/2 in both cases" is for the first cut. After a move it is (|x| − 1)/2, which is what (M3) asks.

## 6. Not checked

* Which demands are allowed was taken from the parity rule of aprime §2, in my own program. That excluded demands are impossible was tested to 14 nodes by complete search; to 42 nodes no excluded pair was ever met by a join or a search.
* The step from A′-26 to Conjecture H, and THREE.md, are not touched.
* I did not repeat the writer's cross-check at 85 to 107 nodes by a walk; §4 stands in its place.
* The writer's programs were not read.

## 7. Own lead

**The two smaller slopes of SLOPE.md §5 pass the same tests.** Each line is an **Observation**.

* *Tail Lemma*, `tails T42 30` and `tails T42 32`: for slope 0.24 (31 to 38 nodes) 45,936,038 allowed demands, for 0.22 (33 to 40 nodes) 104,471,824. 0 open, the writer's numbers.
* *Hand part*, `SLOPE="24 100 30 105" breaks.py 105 107` and `SLOPE="22 100 32 119" breaks.py 119 120`: words with two inner breaks, every q: 39,494 and 32,720 demands, 0 failures.
* *q ≥ 4 beyond 38 nodes* ([`flat.cpp`](slope_A/flat.cpp)): every word at 39 nodes: 13,960,963 allowed demands with 4 ≤ q < μ(n), 2,323,009 searched, 0 open. 40 nodes was not finished. Together with 17 to 38 this supports the writer's guess that q ≥ 4 is enough at every size.

So for 0.24 only the base from 39 to 104 nodes is missing. My walk would need another idea for that: its work grows about tenfold from one step of μ to the next (87 million half-words at 80 nodes, 663 million at 81), because it never merges words.

**Table.** `catpos/slope/left26_refA.txt.gz` in the scratch store: my 2,068,501 leftover demands at 43 to 84 nodes (word, p, q). The 2 GB table of pairs is not stored; it is rebuilt in about 15 minutes.

## Commands

```sh
cd tools/meet/referee/slope_A; B=/tmp/b; mkdir -p $B; F="-O3 -march=native -std=c++17 -fopenmp"
for p in tables walk settle family flat serve; do g++ $F -o $B/$p $p.cpp; done; for p in tails three; do g++ $F -DNTV=35 -o $B/$p $p.cpp; done
$B/tables 42 14 $B/T42 29          # 15 minutes, 2 GB; also proves 17 to 42 nodes
$B/tables 35 14 $B/T35 29; $B/tails $B/T35; $B/three $B/T35
$B/family $B/T42 $B/fam; $B/settle $B/fam
export LOW=7:44,8:48; $B/walk $B/T42 43 84 $B/left; $B/settle $B/left      # LOW: the stronger statement carried at 43 to 48 nodes. About an hour; 81 to 84 are nearly all of it
ENUM=1 RND=30000 $B/walk $B/T42 45 80 $B/rnd                               # random full words; must be part of left
python3 recipe.py 85 85 100 1; python3 breaks.py 85 89; python3 build.py $B/serve 85 86 3000 11; python3 build.py $B/serve 85 88 150 13 rare
```
