# One written size from which every tree is graceful (reader B, 1 Jan 2027 UTC)

> **Theorem.** *Let A = 10^5610 and η = 1/(2A). Every tree with n ≥ n₀ := N(η) nodes is graceful.* Here N is the function given by the finite table in [the middle case, §9](middle_case_B.md#9-the-recipe-for-nη). **n₀ is below a tower of 19 tens,** 10^10^…^10.

**Why it matters.** It leaves only finitely many trees, below a size that is written down. The size is far beyond any computer check.

**Status. Proved (1 Jan 2027).** A complete written argument from three results: [Theorem L](long_stretches_number_B.md) (**Proved**), [the middle case](middle_case_B.md) (**Proved**) and [Theorem F](few_nonleaves_number_B.md) (**Proved**). [Referee A](../../tools/meet/referee/one_size_A.md) found no gap and repeated the size with a second program; the acting helm followed the joining (§1) by hand. All readers are AI.

**Beside it.** C. D. Long claims a far smaller size, every tree with at least 10^550000 nodes, [hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4); not checked by us.

**Credit.** That all large trees are graceful, the three cases, and the way they are joined are F. Folz's, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), who states no size. Ours: the numbers in the three cases.

## 1. The three cases

Let the tree have n nodes, N = n−1 edges, f leaves, q = n−f nodes that are not leaves, and m *stretches* (bare paths between nodes that are leaves or have at least three neighbours).

> **Fact.** m ≤ 2f−3.

*Proof.* A path has f = 2 and m = 1. Otherwise replace each stretch by one edge. The result is a tree with m edges, f leaves and t other nodes, each with at least 3 neighbours. Counting edge ends, 2m ≥ f+3t, and m = f+t−1; so t ≤ f−2 and m ≤ 2f−3. ∎ *Example:* three legs at one node: f = 3, m = 3.

| case | used | its condition | why it holds |
|---|---|---|---|
| f < ηn | [Theorem L](long_stretches_number_B.md) | N ≥ A·m | A·m ≤ A(2f−3) < 2Aηn−3A = n−3A < n−1 = N |
| q < ηn | [Theorem F](few_nonleaves_number_B.md) | n ≥ 10^400·q | n > q/η = 2A·q > 10^400·q |
| f ≥ ηn and q ≥ ηn | [the middle case](middle_case_B.md) | n ≥ N(η), at least ηn of each, 0 < η < 1/2 | n ≥ n₀ |

**The borders meet.** Each tree is in the third row unless f < ηn or q < ηn, so equality falls in the third row, whose theorem asks "at least". Theorem L counts edges, the other two count nodes; the row above has the difference in it, with 3A−1 to spare. f < ηn and q < ηn together cannot happen, as f+q = n and η < 1/2. Theorem F asks q ≥ 1, true for n ≥ 3. The first two rows need no lower bound on n. ∎

*Why this η.* The first row needs 2Aη ≤ 1, the second only η ≤ 10^−400. So the long stretches set η, and the number in Theorem F costs nothing.

## 2. How large is n₀?

**The expression.** n₀ = N(1/(2·10^5610)): run the five lists of the recipe with this η (β₁, θ\*, d, β₂ on the way) and take the largest row. Nothing else enters.

**Count of exponentials.** N(η) is at most 16 exponentials over a fixed power of 1/η, by the table at the end of §9 there. Now 1/η = 2·10^5610 is itself one power of ten. So n₀ is about 17 powers of ten over a number of four digits.

**One number surely above.** [`tower_B.py`](../../tools/meet/referee/check_few_nonleaves_number_B/tower_B.py) runs the recipe with this η, every operation rounded up:

| list | bound for its part of n₀ |
|---|---|
| even, many hubs | 6 tens over 5624 |
| even, one hub | 10 tens over 5635 |
| saved node, many hubs | 13 tens over 5644 |
| saved node, one hub | **17 tens over 5655** |

("2 tens over 7" is 10^10^7.) As 5655 < 10^10, n₀ is below a tower of 17+2 = **19 tens**. There is much room: the top number could be as large as 10^10. For η = 1/4 the same program gives 5, 9, 12 and 16 tens, the heights in the table of the middle case. This number rests on the program; the count of 16 was made by hand.

**What makes it large:** only the middle case. Theorem L and Theorem F have numbers that can be written out in full.
