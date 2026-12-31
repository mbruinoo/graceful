# Referee A on src/blurred/BOUNDED_ERROR.md (31 Dec 2026)

**Verdict: small repairs.** The theorem of section 1 and the stacking lemma stand. **First gap:** the consequences under "What it says about the
earlier results" drop the words "low/high", and two of them are then false. Prior work on the same spider and the same join is missing.

## Stands
* Section 1 theorem (k <= 6E + 2): both halves checked line by line; no gap. It covers both placements of the colours (complementing keeps lengths).
* The graceful numbering of the spider (mine, `work_bounded/chk.py`, k <= 3000). It is not low/high for k >= 2.
* Minimum of max|e| over every low/high numbering equals ceil((k-2)/6) for k = 1..11, each placement run separately, legs taken up to
  interchange (`work_bounded/spider.cpp`; the file reports k <= 7). My own swap search (`ls.cpp 0 k`) hits the same value at
  k = 13, 20, 25, 31, 50, 62, 80, 101, 200.
* Stacking lemma: proof correct; 20,000 random joins (`chk.py`). The centroid step and O(Delta log n) are correct.
* Section 2, as an observation. My own search (`ls.cpp`, my own trees, n = 100,001): complete binary 7 -> 1, random max degree 3 12 -> 1,
  max degree 10 14 -> 1 (80 s; 2 after 45 s). The writer's `flat.cpp` rerun: random10 8 -> 1, subbin 8 -> 1, binary 131,071 8 -> 1.
  Not rerun: the other rows. k = 511 gives 85 with flat; 4095 not rerun (`spider2.py` runs neither).

## Repairs
1. **Class of numberings (the important one).** Section 1 is only about low/high numberings. It says nothing about numberings in general:
   the same spider has a graceful one (e = 0, every block of every length exact).
   * "Exact blocks of length C give |e(t)| < C, so C > (k-2)/6": false for blocks in general (graceful: C = 1). Say "in a low/high numbering".
   * "When C is much smaller than Delta, epsilon cannot go below 1/12" about CONSTANT.md: **does not follow and should be deleted.**
     CONSTANT.md's numberings are not low/high (a unit puts a whole colour class of a chunk low whatever its colour; its section 4 has "same side"
     edges). For a low/high numbering it holds, but only shown where n = 2 Delta + 1.
   * "A constant c(Delta) in question 1 satisfies c(Delta) >= (Delta-2)/6": question 1 of the brief asks for **any** numbering. The bound is only
     for c(Delta) restricted to low/high. Same for "section 1 forces (Delta-2)/6", "c(Delta) of order Delta", "the most one could ask" and "Open".
   * "for all trees the numbers have to cross the middle": read "a method with bounded error for **all** trees must sometimes cross the middle".
2. EXACT.md has the proviso (last block up to 3C/2), so there |e| < 3C/2 and the bound is C > (k-2)/9. Without proviso it is reader B's version.
3. "Open: the measurements say it exists": they suggest it. A bounded-degree c(Delta) is not proved.
4. "Where it stops": length |B| does not require u at A's middle and v at B's extreme; it requires u as far below A's middle as v is below B's top
   (in B's own numbers). Those positions are one instance. The paragraph is a remark about one attempt, not an obstacle.
5. "weaker constant than EXACT.md": against EXACT.md's (Delta-1) log2 n + Delta, the depth Delta ln n is not weaker; it is weaker than reader B's
   (Delta-2) log_(Delta-1) n + 1.
6. Table: `subbin` hangs a path of 2 nodes under each binary node, not one node.

## Prior work (must be added)
* **Rosa, Sirán, J. Graph Theory 19 (1995) 201-215** (**read**: the author's verified AI transcription, whole; already in LITERATURE.md).
  * Proposition 3, Theorems 7 and 8, Corollary 9: the same spider ("m-comet", m = k), the same class (bipartite = low/high labellings): the most
    distinct lengths is floor((5n+4)/6), n = 2k edges. So ceil((k-2)/3) lengths are always missing. Their proof also compares the largest possible sum
    of some lengths with what highs minus lows allows. This is the direct precedent for "this spider is linearly far from alpha".
  * It does not by itself give (k-2)/6 for max|e| (many missing lengths can still leave |e| small), so the bound here is a different quantity.
  * **Lemma 1 is the stacking construction** (B's numbers placed between A's low and high, no condition on u, v). Section 3 should cite it; what
    is added is the bookkeeping of e(t). "Kotzig with the condition dropped" is theirs.
* Brinkmann and others 2012, alpha-deficit (**not reopened**; LITERATURE.md has it read).
* Two web searches: Adamaszek, Allen, Grosu, Hladky, arXiv:1608.01577 (**snippet**: almost graceful, not low/high). Nothing found on max|e(t)|
  for this spider or a bounded-error statement for bounded degree (**snippet-level search only**).
