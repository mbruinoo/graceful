# How many leaves can the weave carry? A page of ideas

31 Dec 2026 · on [`WEAVE.md`](WEAVE.md) (W§) and §9 of [`WEAVE_SHORT.md`](WEAVE_SHORT.md) · on paper only, nothing run · **nothing here is a theorem except the one line marked so**; exponents are estimates, not checked

**What came out.** With the text as it stands and bounded degree, L about n^(1/9) looks possible when all stretches are long. The three losses are named below. If the strands could be sorted in about log w stages in place of w·log w, the natural goal is much better: **all stretches at least a power of log n, and no other condition on L.** That would meet [Theorem V](VANISHING.md) (at least n^(1−c) leaves, bounded degree) in the case of long stretches.

## 1. Reading the constants of W§10

Degrees at most Δ, m ≤ 2L−3 stretches.

| quantity | size | why |
|---|---|---|
| w | about m² | H, the longest stretch, must keep enough strands (w ≥ 40m²) |
| K | about w·log w | Lemma 2: one 3-cycle after the other |
| rows of the upper parts | (w+L)·K | up to w rows of type 3.3 |
| B, half of an error | at most w·(w+L)·K, about w³ log w | strands times rows |
| R, rows in all | at least about m·B | places for 8m exchange rows |

So N = Rw is at least about m·w⁴·log w, that is m⁹ log m. *This is where n^(1/9) comes from.*

**Degree matters:** W asks k ≥ L+2, so w ≥ 3^(L+2), only because a branch node may have many leaves near it in its row (positions q±3^j, W§3.1). With degrees at most Δ, k ≥ Δ is enough. For large degrees the leaves could be put in place by Lemma 10 of WEAVE_SHORT instead.

## 2. A wall: wide rows are needed

> **Every edge joins neighbouring rows, so the number of rows is at most the diameter plus 1. Some row has at least n/(diameter+1) nodes.** *(Complete proof: a path between the first and the last row passes every row.)*

*Example.* A balanced binary tree whose edges are replaced by paths of ℓ edges: n is about 2Lℓ, the diameter about 2ℓ·log₂L. So w is at least about L/log₂L, whatever ℓ is. "Keep w small and lay the tree along the rows" works only for trees that are long and thin. In general w must be about as large as L up to a logarithm, and then *many special nodes must share a row.*

## 3. Three savings, in the order of what they bring

1. **Sorting in about log w stages.** In two plain stages *all* lines of one direction can be turned at the same time, each by its own 3-cycle. So blocks of 9 can be permuted at the same time, each by its own even permutation, in a bounded number of stages. Any permutation of a table is one within the columns, one within the rows and one within the columns again (Hall's theorem); doing this digit pair by digit pair would give about log w stages. *What is missing:* these inner permutations may be odd in some blocks, and only even ones are to be had. Ways out: blocks of 27; the free choice in Hall's theorem; exchanging the two strands of an arc. **This is a clean question of its own: is every even permutation of 0, …, 3^k−1 a product of C·k of these parallel steps?**
2. **No rows of type 3.3.** They fix N modulo w and cost a factor w in B. Fix N by one special row with s extra edges in place of s rows (Lemma 11 makes rows of width w+β; β can be large if there are enough marks).
3. **All exchange rows at the same time.** The 8m exchange rows stand one below the other. Different blocks of 9 in the same row could each do their own exchange. Then R need not grow with m. The same for the special rows: many clusters in the same two rows is just Lemma 11 with a large F.

*A limit of Lemma 10:* the changed edges need different marks. With random marks there may be only about 3^(t/2) of them, about w^(1/6). For Lemma 11 with about w/log w special nodes this is too few. Two ways: more marked digits, or many copies of one solution in different places. The first question there: how large can the share of marked digits be so that the finite check still passes?

## 4. If all three go through

w about L (up to logarithms), about log w stages between any two events, a bounded or logarithmic number of events along each stretch: then stretches of length (log n)^C would be enough, for any L. *Smallest place where this breaks at present:* point 1, the parity of blocks; next, H. For a tree with all stretches about equal, no single stretch can take what the others leave, so the "rest" must be spread over many stretches at the same time.

**First step I would take:** the parity question in 3.1. It is finite in nature (k = 2, 3 by hand or a small program), and a yes alone brings K from w·log w to log w, so the n^(1/9) of §1 to about n^(1/7).
