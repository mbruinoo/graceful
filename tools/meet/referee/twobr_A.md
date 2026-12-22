# Referee report twobr_A: two brackets per step, and folds only

**Result.** The two-bracket theorem is right for every graceful line of every tree, all sizes: I found no false step in [§1 of the write-up](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/loopstep/WRITEUP.md). §2 is right too, apart from one small case (3 nodes) and a convention for the star, both repaired below. What §1 gives is that Kotzig's graph becomes connected once *two* brackets may move together. It does not give Kotzig's one-bracket conjecture, and it does not give a graceful line for any new tree.

Referee twobr_A, 22 Dec 2026. Own code, from scratch, in [`work_twobr_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_A). I have not read twobr_B.

| claim | verdict |
|---|---|
| §1 recipe: a, x, m exist, both new brackets fit on slots 0..N | NO GAP FOUND (one point to add: a = μ can happen with a not on v) |
| §1 the result is a tree | NO GAP FOUND |
| §1 the result is a graceful line | NO GAP FOUND |
| §1 v gains a child, loses none | NO GAP FOUND |
| §1 at most N − deg(v) steps to the star; one rooted tree of lines | NO GAP FOUND |
| §1 any two lines joined by at most 2(N − 1) steps | NO GAP FOUND |
| §1 one bracket not enough if v must gain each time, smallest case 4 nodes | NO GAP FOUND |
| §1 check count "one bracket was enough in 266,212" | number right, wording misleading: see 1.6 |
| §1 "tidier version" fails first at 13 nodes | NO GAP FOUND; the count for the version as worded is 37 loops, 32 is a different count |
| §2 least largest step = longest loop | GAP REPAIRED (convention: count only loops off v) |
| §2 a path with v at its end has only the zigzag | NO GAP FOUND (induction written out in 2.2) |
| §2 longest loop = order of 2 modulo 2N − 1 up to sign | NO GAP FOUND (two missing lines supplied in 2.3) |
| §2 N = 2^s gives s + 1 | **FALSE at s = 1** (3 nodes: N = 2, longest loop 1). GAP REPAIRED: true for every s ≥ 2 |
| §2 "as small as it gets" | GAP REPAIRED (reason supplied; N = 2^(s−1) + 1 is just as good) |
| §2 2N − 1 = 5^s gives 2(2N − 1)/5; more than 0.79 N infinitely often | NO GAP FOUND (0.79 needs s ≥ 3) |

---

## 1. The two-bracket step, line by line

Write p(c) for the node that c hangs on, and "branch at c" for c with everything below it.

**1.1 The nodes a, x and m exist.** L is not the star, so some slot is not on v and μ exists. π is a permutation of 1..N ([README §30](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)), so there is exactly one a with π(a) = μ and one x with π(x) = a. A slot on v has π(c) = c, so π permutes the slots on v among themselves, and therefore the others too. So a and x are not on v.

*To add.* π(c) = c does not say that c is on v: c may hang on 2c. Then a = μ is possible with a off v. In that case the bracket of length a is a's own, so x = a, and the first case applies. So in the second case a ≠ μ, and the two brackets really are two different ones. The write-up's "x = a or" covers this without saying why.

**1.2 First case, a in the branch C at x.** Taking off x's bracket leaves two pieces, C and the rest. 0 is in the rest and a is in C, so (0, a) joins them. Tree. NO GAP FOUND.

**1.3 Second case, a not in C.** Two different brackets come off, so there are three pieces. x may lie below a or not. Either way the pieces are C in full, the branch at a without C, and the piece of v. (0, a) joins the last two. Every slot of C is off v: x is, and any other node of C hangs on a node of C, which is not v. So every slot of C is at least μ, and 0 ≤ m − μ < m. The slot m − μ is below the smallest slot of C, so it is outside C, and (m − μ, m) joins C to the rest. Tree. If m = μ this bracket is (0, μ), and v gains two children. NO GAP FOUND.

**1.4 Graceful, and v gains.** The lengths taken off are a and μ, and the same two are put back. The brackets that come off belong to x and a, neither on v, so v loses nothing. (0, a) was not there before, since a was off v. So v gains one or two children. NO GAP FOUND.

**1.5 The bounds.** deg(v) rises by at least 1 each step and the star is the only line with deg(v) = N. So at most N − deg(v) steps. The step is a fixed rule and always raises deg(v), so following it never cycles and ends at the star: one rooted tree of lines. Every step can be undone by a step of the same size, and deg(v) ≥ 1, so any two lines are at most 2(N − 1) apart. NO GAP FOUND.
* "Star" must mean the star with its centre on slot 0. The star with its centre on slot N is an ordinary line here.
* The first bound is reached: the longest run is exactly N − 1 steps at 3, 4, 6, 9, 10, 12 and 13 nodes. I did not look at whether 2(N − 1) is ever needed.

**1.6 One bracket is not enough.** On 0-3, 1-3, 2-3 the only jumps onto v are length 2 to 0-2 (then 0-2-3 closes a ring) and length 1 to 0-1 (then 0-1-3 closes a ring). On 3 nodes one jump does it. So 4 nodes is the smallest. NO GAP FOUND.

The write-up's "one bracket was enough in 266,212" counts the lines where *this recipe* stops after one bracket. Lines where *some* single jump gives v a child are far more: 926,953 of the 1,112,031 at 12 nodes.

**1.7 The tidier version.** No exception to 12 nodes. At 13 nodes I find 37 loops where the version as worded fails (y goes onto v and the node before y takes over y's old length), and 32 of them where no two nodes of the loop can trade lengths at all. The write-up gives 32. The printed loop 2 → 8 → 5 is one of the 32. Every line to 13 nodes has a loop where it works.

**1.8 Tests** ([`ex.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_A/ex.cpp), [`big.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_A/big.cpp)). Each step was tested from the definition: brackets inside 0..N, one of each length, one piece, number of brackets changed, degree of v up.
* Every graceful line of every tree on n ≤ 13 (8,733,628 lines at 13): 0 wrong.
* Random lines, run all the way to the star: 0 wrong.

| nodes | lines | steps |
|---|---|---|
| 13 | 2,385,979 | 17,732,678 |
| 30 | 343,604 | 7,975,558 |
| 100 | 18,965 | 1,743,933 |
| 300 | 1,459 | 424,326 |
| 1000 | 70 | 69,254 |

The random lines start from random slots and are repaired by random jumps until they form one tree. They are not uniform, and the star is not used to make them.

## 2. Folds only, line by line

**2.1 Step size = longest loop.** A fold or unfold changes only nodes in whole loops. So a loop of k ≥ 2 nodes, absent in the star and present in L, must appear whole in some step, and no node of it is on v, so that step moves at least k brackets. This holds for unfolds alone and also for any mixture of folds and unfolds. Going the other way, folding the loops one at a time is allowed by the loop move of [README §30](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) and never moves more than the longest loop.

*GAP REPAIRED.* Nodes on v are loops of length 1 but need no step. So read "longest loop" as "longest loop off v, and 0 for the star". A node c hanging on 2c is a loop of length 1 off v and needs a step of size 1. With that reading the statement is exact. Tested with folds and unfolds mixed freely, on every line to 8 nodes: equal every time ([`fold.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_A/fold.py)).

**2.2 Only the zigzag.** *Induction.* Suppose the brackets N, N − 1, …, N − i + 1 are the first i brackets of 0, N, 1, N − 1, …. The slots they use are an outer block at each end. All of these slots are full except the current end e of the path (slot 0 is full after one bracket because v is an end; the others have two). So bracket N − i must lie inside the free middle slots plus e. That is a stretch of N − i + 1 slots with e at one side, and only one bracket of length N − i fits: the one from e to the far side. So the next bracket is forced, and it continues the zigzag. NO GAP FOUND. Search over all lines with v at the end confirms one line each for 2 to 12 nodes.

**2.3 Doubling.** In the zigzag, slot N − j on the high side hangs on slot j, so its length is N − 2j. A slot i on the low side hangs on N − i + 1, so its length is N + 1 − 2i. Write c = N − j. In the first case j goes to 2j; in the second, i = N − j and j goes to 2N − 1 − 2j. Both are 2j or −2j modulo M = 2N − 1, and the values 0..N − 1 are one representative of each pair ±j. So π is doubling up to sign.

*Two lines to supply.* j = 0 is slot N, on v. For j ≥ 1 the loop length is the least k with 2^k ≡ ±1 modulo M / gcd(j, M), which divides the value for j = 1. So the longest loop is the one through j = 1, as claimed (N ≥ 2). NO GAP FOUND. Checked for every N from 2 to 1499 ([`path.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_A/path.py)).

**2.4 N = 2^s.** M = 2^(s+1) − 1, so 2^(s+1) ≡ 1. For i ≤ s we need 2^i + 1 < M, which is 2^s > 2, so s ≥ 2. **At s = 1 the claim is FALSE**: the path 0-2, 2-1 has M = 3, 2 ≡ −1, and longest loop 1, not 2. *Repair:* say s ≥ 2. The "at most s + 1" in README §30 is right as it stands.

*"As small as it gets"* (reason missing). 2^k ≡ ±1 modulo M with k ≥ 1 needs 2^k + 1 ≥ M, so k ≥ 1 + log₂(N − 1) for every N ≥ 2. So N = 2^s is best possible (s ≥ 2). So is N = 2^(s−1) + 1, where k = s. For N ≤ 1499 the bound, rounded up, is met only at N = 2^s and 2^s + 1. This also settles the headline question for *every* path with v at its end: no fixed fold size works, whatever N.

**2.5 2N − 1 = 5^s.** 2 generates the units modulo 25, hence modulo every 5^s (classical). Their number is 4·5^(s−1), and −1 is the halfway power, so k = 2·5^(s−1) = 2(2N − 1)/5 = 0.8 N − 0.4. This is above 0.79 N exactly when N > 40, so from s = 3 on (N = 63, k = 50). At s = 2, N = 13, it is 10, or 0.77 N. NO GAP FOUND.

## 3. What the theorem gives, and what it does not

**Gives.** Kotzig's graph with "change one bracket" replaced by "change at most two" is connected, for every size, with any two lines at most 2(N − 1) apart. The route is explicit.

**Does not give the Graceful Tree Conjecture, or any new tree.** Every step starts from a graceful line that is already in hand. All lines on the way have the same N + 1 nodes, so none of them is a smaller piece of the target; they are different trees of the same size, and v's degree changes at every step. Going up from the star, the theorem does not say which trees are met: only trees that have a graceful line are, which is no information.

**Does not give Kotzig's conjecture** (Observation D in [README §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)): there one bracket changes at a time and *every* line on the way must be a tree. The theorem would imply it if each two-bracket step could be replaced by a walk of single jumps. That is not argued here. Kotzig's 1984 paper is still unopened, and its abstract may already cover the two-bracket statement, so the write-up's "not a claim of novelty" should stay.

### Can the two brackets go one at a time?

**No, not always.** Smallest line: **4 nodes, 0-3, 1-3, 2-3.**

* *Length a first never works* (argued). In the second case a is not in C, so with x's bracket off, (0, a) has both ends outside C and closes a ring.
* *Length μ first* works exactly when one of m and m − μ is in the branch at a and the other is not. Since m is in C, this reads: x is below a and m − μ is not, or x is not below a and m − μ is.
* On 0-3, 1-3, 2-3: μ = 1, a = 2, x = 1, m = 1. Length 2 first closes the ring 0-2-3; length 1 first closes the ring 0-1-3. Going through trees takes three jumps: 2-3 → 1-2, then 1-3 → 0-2, then 1-2 → 0-1.

**If the two brackets may jump several times but nothing else may move,** 4 nodes is still possible. The smallest line where it is impossible has **5 nodes: 0-4, 1-4, 0-2, 2-3**, where the step goes to the star. With 0-4 and 0-2 fixed, the only trees are {0-3 with 0-1 or 1-2} and {1-4 with 2-3 or 3-4}. To cross, the length-3 bracket would have to jump while the length-1 bracket stays, and each such jump closes a ring or leaves a slot loose. With all brackets free it takes 5 jumps.

| nodes | two-bracket steps | two single jumps | three jumps of the same two | impossible with only those two |
|---|---|---|---|---|
| 4 | 1 | 0 | 1 | 0 |
| 5 | 6 | 1 | 1 | 4 |
| 8 | 502 | 127 | 116 | 259 |
| 10 | 17,126 | 3,952 | 4,193 | 8,981 |
| 12 | 845,819 | 176,411 | 197,815 | 471,593 |
| 13 | 6,844,718 | 1,339,489 | 1,608,839 | 3,896,390 |

**Observation** (n ≤ 9, exact): with all brackets free, every such step can be replaced by single jumps, and the most ever needed is 3, 6, 6, 8, 9, 10 at 4, 5, 6, 7, 8, 9 nodes. So no fixed small number of single jumps is in sight as a substitute.

## 4. Suggested edits to the write-up

1. §1, proof step 1: add "π(c) = c also happens when c hangs on 2c; then x = a and the first case applies".
2. §1, checks: "the recipe needed only one bracket in 266,212 of them".
3. §1, tidier version: 37 loops for the version as worded; 32 where no two nodes can trade at all.
4. §2: "longest loop off v (0 for the star)"; "N = 2^s, s ≥ 2"; add the reason k ≥ 1 + log₂(N − 1).

With these, §1 has one independent referee with no gap found. The second report decides its status word.

## 5. Commands

```sh
cd tools/meet/referee/work_twobr_A; O=$(mktemp -d)
g++ -O3 -march=native -o $O/ex ex.cpp; g++ -O3 -march=native -o $O/big big.cpp
for n in 4 5 6 7 8 9; do $O/ex $n 1; done; for n in 10 11 12 13; do $O/ex $n; done   # 13: about a minute
$O/big 13 40 1; $O/big 30 40 2; $O/big 100 40 3; $O/big 300 40 4; $O/big 1000 40 5    # time-limited, so line counts vary
python3 path.py; python3 fold.py
```
