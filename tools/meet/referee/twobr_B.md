# Referee twobr_B: two brackets at a time, and folds only

**Both results hold.** From every graceful line that is not the star, the recipe of §1 moves at most two brackets and hangs at least one more node on v; I found no gap.
So all graceful trees on slots 0..N are joined by steps of at most two brackets, any two of them within 2(N − 1) steps.
In §2, folds need steps exactly as long as the longest loop, and on the zigzag that is more than 0.79 N for infinitely many N.
**One small claim is false:** "N = 2^s: k = s + 1" fails at N = 2 (3 nodes), where the longest loop has length 1. It is right for every s ≥ 2.
**Literature:** the one-bracket statement is in print as Kotzig's conjecture, by the [README §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) reading of Van Bussel's thesis. The two-bracket statement was not found, but Kotzig's 1984 paper, the likeliest place, could not be reached.

| claim | verdict |
|---|---|
| §1 line 1: π is a permutation; a and x are not on v | **NO GAP FOUND** |
| §1 line 2: one bracket is enough when a is in the branch at x, x = a included | **NO GAP FOUND** |
| §1 line 3: three pieces, C whole | **GAP REPAIRED** (one sentence on x below a, and why the two brackets differ) |
| §1 line 4: m − μ ≥ 0 and outside C | **NO GAP FOUND** |
| §1 line 5: the result is a tree and a graceful line, and v gains a child | **NO GAP FOUND** |
| at most N − deg(v) steps; rooted tree of lines; 2(N − 1) | **NO GAP FOUND** |
| "one bracket is not enough if v has to gain each time", smallest case 4 nodes | **NO GAP FOUND** |
| "tidier version": no exception to 12 nodes, **Fails** at 13 | **NO GAP FOUND** (confirmed by my own run: 32 loops with no trade at all, 37 with none that puts a node on v) |
| §2: least step size = longest loop, in any order | **GAP REPAIRED** (exclude the star; also true when folds and unfolds are mixed) |
| §2: with v at the end of a path the zigzag is the only line | **GAP REPAIRED** (the reason given is garbled; proof below) |
| §2: π is doubling modulo 2N − 1 up to sign; longest loop = least k with 2^k ≡ ±1 | **NO GAP FOUND** |
| §2: N = 2^s gives k = s + 1 | **FALSE** at s = 1 (N = 2, 3 nodes: k = 1); **NO GAP FOUND** for s ≥ 2 and s = 0 |
| §2: "as small as it gets" | **GAP REPAIRED** (k ≥ 1 + log₂(N − 1), attained at N = 2^s + 1) |
| §2: 2N − 1 = 5^s gives k = 2(2N − 1)/5; more than 0.79 N infinitely often | **NO GAP FOUND**, from s = 3 (N = 63) on; 11^s gives more than 0.9 N |
| §2: leaf steps do the zigzag one node at a time | **NO GAP FOUND** |

Refereed text: [`src/loopstep/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/loopstep/WRITEUP.md) §1 and §2 only. I did not read `twobr_A.md`. My code is in [`work_twobr_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_B). I opened the author's `swap.cpp` once, to see what "trade" means, before writing mine.

---

## 1. Two brackets

**Line 1.** Each node c ≥ 1 owns the bracket to its parent, so there are N owners and N lengths, each used once. A node c on v has π(c) = c. So π maps the nodes on v to themselves, and therefore the other nodes to themselves. μ is not on v, so a = π⁻¹(μ) and x = π⁻¹(a) are not on v either.

**Line 2.** The branch C at x does not contain slot 0. If a is in C, the bracket (0, a) joins C to the rest. It is not already there, because a is not on v. The case x = a means π(a) = a = μ with a hanging on 2a, and one bracket is again enough.

**Line 3, repair.** Three things to add.
* The two brackets are different: their owners are x and a, and x ≠ a here.
* The bracket of a does not lie inside C. If the parent of a were in C, then a would be in C. So C stays whole.
* x may itself lie below a. Then "the piece with a" is the branch at a *without* C. Nothing else changes: (0, a) joins that piece to the piece of v.

**Line 4.** Take a node c in C. Its parent is the parent of x (when c = x) or a node of C. Neither is 0, because x is not on v and 0 is not in C. So c is not on v, and c ≥ μ. Hence m − μ is a slot. It is smaller than m, the smallest slot of C, so it is outside C. If m = μ the branch goes straight onto v, and v gains two children.

**Line 5.** The lengths a and μ are taken away and put back. The two brackets removed belong to a and x, neither of them on v, so v loses nothing and gains a. ∎

**Bounds.** Slot 0 has at least one child in every line (the bracket of length N) and N children only in the star. Each step raises the number by at least 1, so N − deg(v) steps are enough. The step is determined by the line, and the number of children of slot 0 strictly rises, so following steps never returns: the lines form one rooted tree with the star at its root. A step read backwards also moves at most two brackets, so two lines are at most 2(N − 1) steps apart. The bound N − deg(v) is met by the recipe on some lines at every size from 3 to 11 nodes. I did not look at whether 2(N − 1) can be lowered.

**The 4-node example.** On 0-3, 1-3, 2-3 the only ways to give 0 a new child with one bracket are 0-2 for 1-3 and 0-1 for 2-3. Each closes a loop and leaves a node loose. On 3 nodes the only non-star is 0-2, 1-2, and one bracket is enough.

**Break test** ([`exh.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_B/exh.cpp), everything tested from the definition):

| n | lines | wrong | recipe moved one bracket | no single jump at all gives v a child |
|---|---|---|---|---|
| 4 | 4 | 0 | 2 | 1 |
| 8 | 752 | 0 | 249 | 196 |
| 10 | 23,576 | 0 | 6,449 | 4,875 |
| 11 | 155,632 | 0 | 37,405 | 26,100 |
| 12 | 1,112,032 | 0 | 266,212 | 185,078 |
| 13 | 8,733,628 | 0 | 1,888,909 | 1,222,047 |

The counts of lines agree with [OEIS A033472](https://oeis.org/A033472). The write-up's 266,212 is confirmed, but it counts lines where *the recipe* used one bracket. *Some* single jump gives v a child on 926,953 of the lines at 12 nodes; say which is meant.
Random lines on 12, 40, 100 and 250 nodes, taken all the way to the star ([`big_and_zig.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_B/big_and_zig.py)): 768 lines, 19,706 steps, 0 wrong.

**The tidier version.** My own count at 13 nodes, over every line: 32 loops where no two nodes can trade lengths, as the write-up says. In 37 loops no trade puts one of the two straight onto v; the text's "32" is the first number, so give both. The example with loop 2 → 8 → 5 is among the 32. No exception from 4 to 12 nodes, and every line that has a loop of length at least 2 still has one where the trade works, to 13 nodes. I did not re-run the 49 million random lines.

## 2. Folds only

**Step size = longest loop, repaired.** *Let L be a graceful line that is not the star. The least K for which the star reaches L by folds and unfolds of at most K nodes, mixed in any way, is the longest loop of L.*
* *Not smaller.* Let C be a loop of L of length k ≥ 2, and look at the last step that changes the parent of a node of C. It is an unfold, since a fold would leave that node on v, and no node of C is on v in L. Let Z be the set it takes off v. By the loop move ([README §30](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), "exactly when") π maps Z onto itself after the step. On C, π already has its final values. So Z contains the whole loop C, and has at least k nodes.
* *Enough.* Fold the loops of L one at a time, and read that backwards.
* For k = 1 every step has at least one node, and L is not the star, so K ≥ 1.
* The star needs no step, although its loops have length 1. That is why it must be excluded.

This is stronger than the text, which argues for unfolds only. Test ([`folds.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_twobr_B/folds.py), folds found by trying every set of nodes, without using loops): 0 differences on every line on 3 to 9 nodes.

**The zigzag is the only line, repaired.** The text says "slot N is used up by 0 and N". The proof needs this instead. Lay the brackets from the longest down. Claim: they are 0–N, 1–N, 1–(N − 1), 2–(N − 1), and so on. Suppose the brackets N, …, N − t + 1 are laid that way. They form a path from 0, and every node on it except its last one is full: slot 0 because it is an end of the path, the others because they have two brackets.
* t = 2s: the last node is s, and 0..s − 1 and N − s + 1..N are full. The bracket (i, i + N − 2s) needs i ≥ s and i + N − 2s ≤ N − s, so i = s.
* t = 2s + 1: the last node is N − s, and 0..s and N − s + 1..N are full. The bracket (i, i + N − 2s − 1) needs i ≥ s + 1 and i ≤ s + 1.

So each bracket has one place. ∎ (Exhaustive check: exactly one line at each size from 3 to 9 nodes.)

**Doubling.** Slot N − j with 2j ≤ N − 1 hangs on slot j, so its length is N − 2j, and j goes to 2j. A lower slot i = N − j ≥ 1 hangs on N − i + 1, so its length is N − 2i + 1 = N − (2N − 1 − 2j), and j goes to 2N − 1 − 2j. Both are "2j up to sign modulo M = 2N − 1", written in 0..N − 1. The loop of j = 1 has length k, the least k with 2^k ≡ ±1 (mod M). Every other loop length divides k, since 2^k·j ≡ ±j. So k is the longest. Checked for N = 1 to 399.

**N = 2^s.** Here M = 2^(s+1) − 1, so k ≤ s + 1. For s ≥ 2 and 1 ≤ i ≤ s we have 0 < 2^i − 1 < 2^i + 1 < M, so no smaller i works and k = s + 1. **For s = 1, M = 3 and 2 ≡ −1, so k = 1, not 2.** The line is 0-2, 1-2: both loops have length 1. The write-up checked from 4 nodes on, which is why this was not seen. README §30 says "at most s + 1" for the same family, which is right.

**"As small as it gets", repaired.** M divides 2^k − 1 or 2^k + 1, so 2^k ≥ M − 1 = 2(N − 1), that is **k ≥ 1 + log₂(N − 1)** for every N ≥ 2. Equality holds exactly at N = 2^s + 1, where M = 2^(s+1) + 1 and k = s + 1. The value at N = 2^s (s ≥ 2) is this bound rounded up. So 2^s + 1 is the sharper example, with one node more and the same k.

**Powers of 5.** 2 has order 4 modulo 5, and 2⁴ = 16 is not 1 modulo 25, so 2 is a primitive root modulo every 5^s. Its order is 4·5^(s−1), and −1 is its half-way power, so k = 2·5^(s−1) = 2(2N − 1)/5 = 0.8 N − 0.4. This is more than 0.79 N exactly when N > 40: N = 63 (k = 50), 313 (250), 1,563 (1,250), and so on. It is not yet true at N = 3 and 13.

**A free improvement (argued here, not refereed).** The same argument works for 11: 2 is a primitive root modulo 11 and modulo 121. So 2N − 1 = 11^s gives k = 5(2N − 1)/11, more than 0.9 N for every s ≥ 2 (N = 61: k = 55; N = 666: k = 605). No line can do better than k = N − 1 for N ≥ 2, because the N − 1 values j = 1..N − 1 are all there is; that is reached, among others, at N = 2, 3, 4, 6, 7, 10, 12, 15, 19, 24, 27, 30.

**Leaf steps.** Every bracket of the zigzag passes over, or ends at, the gap in the middle where the far leaf sits. Taking that leaf off and closing its gap removes the bracket of length 1 and shortens all others by 1, which gives the zigzag one node shorter. Checked for N = 2 to 399.

## 3. Literature

*Read here (searched by keyword, with the passages around each hit).*

* **Gallian, DS6**, the copy served by [combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6) today. It cites Kotzig 1984 as [2016], and the only passage I found on it is about cycles: "In 1984 Kotzig [2016] once again investigated the gracefulness of rCs as well as graphs that are the disjoint union of odd cycles." **Nothing about trees, transformations or connectedness.** Near names that mean something else:
  * "elementary parallel transformation" (Hegde and Shetty): delete u₀v₀ and join u and v, where the path from u₀ to u is as long as the path from v₀ to v. It turns *some* trees (Tp-trees) into paths and is one bracket at a time in spirit, but nothing is said about all graceful trees.
  * "elementary transformation" of a path in a grid (path-like trees), and of Pm × Pn (Barrientos and Minion).
  * "component moving transformations" (Mishra and co-authors, lobsters), and "edge-switching technique" (Barrientos, on C4t).
  * "vertex switching" is a different operation. "Flip graph" and "graceful tree graph" do not occur in this sense.
* **Gnang and Wass, [arXiv:1808.05551](https://arxiv.org/abs/1808.05551)** (v7), §4. **The closest relative I read.** They define when two functional directed graphs are "at edge edit distance at most k from one another". Algorithm 4.0 changes one sign, which swings one bracket to the other side of its owner with the length kept. Proposition 4.1: "Algorithm 4.0 identifies all gracefully labeled functional directed graphs at edge edit distance at most one from Gf." That is a list of neighbours. It does not ask for trees, and nothing is said about reaching every graceful tree. LITERATURE.md lists this paper only for the permutation; this section deserves a line.
* **Gnang, [arXiv:2202.03178](https://arxiv.org/abs/2202.03178)** (v3) and [arXiv:1811.07614](https://arxiv.org/abs/1811.07614). "Transformation" there means the monoid of all maps, and the local step re-hangs sibling nodes on their grandparent. No statement on a fixed label set was found.
* **Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564)**: transfers of leaves; no connectedness statement found. **[arXiv:math/0503484](https://arxiv.org/abs/math/0503484)**, **[arXiv:1003.3045](https://arxiv.org/abs/1003.3045)**, **[arXiv:2511.11331](https://arxiv.org/abs/2511.11331)**, and Van Bussel, *Relaxed graceful labellings of trees*, [EJC 9 (2002) R4](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i1r4): no hit. MathWorld, [Graceful Tree](https://mathworld.wolfram.com/GracefulTree.html) and [Graceful Graph](https://mathworld.wolfram.com/GracefulGraph.html): no hit.
* **OEIS [A033472](https://oeis.org/A033472)** cites Kotzig 1984, "esp. 200, 204", for the number of gracefully labelled trees.

*Not read, known second-hand.*

* **Kotzig 1984 itself**: not reached.
* **Van Bussel's thesis (2000)**: its two hosts are blocked from here. A web search summary, which called its own snippet garbled, says the thesis notes that whether any gracefully labelled tree can be obtained from another remained a conjecture. That agrees with README §3, but it is not a reading.
* **Edwards and Howard's survey of graceful trees**: not reached.
* Four web searches (Kotzig's graph; edge switching and flip graphs; reconfiguration and Markov chains; the thesis) gave no paper with a one- or two-bracket connectedness statement for graceful trees. Flip graphs of *plane* spanning trees came up often: a relative in form only.

**What this supports.** The one-edge statement is **in print as a conjecture** (Kotzig, through Van Bussel, as quoted in README §3). The two-edge statement was **not found**. The abstract quoted there announces a transformation "creating any graceful tree on n vertices from one such tree". If Kotzig's transformation may move two edges, his paper could contain §1. Both facts fit together that way: one edge open, some larger move settled. That is a guess, and pp. 197–204 are the pages to get. Do not call §1 new until then.

## 4. Suggested edits to the write-up

1. §2: "N = 2^s with s ≥ 2: k = s + 1", or use N = 2^s + 1, which needs no exception.
2. §2: replace "slot N is used up by 0 and N" by the sentence in §2 above.
3. §2: "for every line that is not the star"; and "by folds and unfolds in any mixture".
4. §1 line 3: add that x may lie below a.
5. §1 checks: "the recipe needed only one bracket in 266,212 of them".

## Commands

```sh
cd tools/meet/referee/work_twobr_B
g++ -O3 -march=native -o /tmp/exh exh.cpp && for n in 4 8 10 11 12; do /tmp/exh $n; done
for i in 0 1 2 3; do /tmp/exh 13 $i 4 & done; wait      # n = 13 in four parts, add the counts
python3 big_and_zig.py; python3 folds.py 9
```
