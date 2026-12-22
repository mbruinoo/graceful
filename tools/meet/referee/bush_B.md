# Referee bush_B: rings of any shape, long spines, two combs, `src/blocks/WRITEUP.md`

**Result.** The mathematics holds. No claim is false; one side remark ("a waiting end sinks, so all open ends must be continued") needs a bound on
the degrees, and two sentences need rewording. **The depth law is right at every size**, and I prove it below.
Two things change how the results should be told:

1. **Theorem 2 has a one-line formula for all lengths at once**, and it is **Classical**: take a graceful line of the bare path with c on the last slot (Rosa), double it, drop
   the leaves into the odd slots (Stanton and Zarnke). No table is needed (§5). The same formula hangs three, four, … combs on c as soon as the bare *spider* has a line with c at an end.
2. **The method of Theorem 1 is in the literature**, a few weeks older: [Younso, *A finite certificate for graceful labelings of subcubic lobsters*](https://hexagonmath.org/2611.01156v1)
   (27 Nov 2026) has the ring lemma, the ports and the finite closed table over all words, for 4 of our 8 bushes. For Theorem 1 *with all 8 bushes* I found no published result (§7).
   The four-legged spiders in the write-up's summary are **Classical** for all lengths.

Refereed text: [`src/blocks/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/WRITEUP.md). My code: [`work_bush_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B),
written from the definitions; [`runall.sh`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/runall.sh) repeats the numbers. I did not read `bush_A.md`.

| claim | verdict |
|---|---|
| §1 the joining length of a block is forced | **NO GAP FOUND** |
| §2 ring lemma | **NO GAP FOUND**; one phrase to reword |
| §2, §3 landing argument | **NO GAP FOUND**; written out as an induction below |
| Theorem 1: any spine, at most 3 further nodes at each spine node | **NO GAP FOUND**. Computer-assisted: table made again, own checker, whole trees to 2,951 nodes |
| spiders a, b, c, d with c, d ≤ 7 | **NO GAP FOUND** (28 of 28 pairs, own checker); **Classical** for all a, b, c, d |
| "at the tip at most 36 spine nodes change" | true of one table only: mine gives 46 |
| §4 depth law | **NO GAP FOUND**, proved for all sizes; every throat line to 16 nodes, 0 wrong |
| two bare legs never grow together at bounded depth | **NO GAP FOUND**; exact form below |
| "a waiting end sinks … all open ends must be continued again and again" | **GAP REPAIRED**: needs bounded degree; without it, false at 3 nodes |
| Theorem 2: two combs of any lengths, v on slot 0 | **NO GAP FOUND**, and a second, table-free argument (§5) |
| trunk with side combs, 2⌊(a − 4)/16⌋ + 9 | **NO GAP FOUND**; + 4 is already enough |

Not checked: the one-large-bush table (474 of 482), the two-arm table of §4, §1's counts and §6. They were not among the claims given to me.

---

## 1. Ring lemma

Let w be on the low side of H's throat, t nodes between it and the throat, R on m nodes, throat of R above x, x on slot t of R. R goes in mirrored.
Count from the throat of H, position 0 being the first slot of R:

```
      w  . . t nodes . .  |  R mirrored: 0 ............... m-1 |  rest of H
position   -1-t           |      throat of R      x = m-1-t    |
```

* w–x has length (m − 1 − t) + 1 + t = m. Brackets of H had 1 … h − 1 and each passes over all of R: now m + 1 … m + h − 1. R has 1 … m − 1. All lengths once.
* In R the throat is above x. Mirrored, it is below x, so it lies **between w and x**, and w–x passes over it. So does every bracket of H.
* Each node of R keeps its number of nodes to the throat, since w–x and H add nothing inside R. A v on slot 0 of H stays there: nothing is put below it.
* w above the throat is the mirror image: x on position t, w on m + t, length m, R not mirrored.

*Reword:* "the throat of R lies beyond x seen from w" says the opposite of what is used. It should be "between w and x". H need not be a tree; only "every bracket passes over the throat" is used.

## 2. Landing argument

The text leaves the induction to the reader. Written out: for a home set h let P(h) be "*every word of at least r letters can be finished, if the node before it can have each depth in h*".

*By induction on the length of the word.* Follow the word letter by letter from h, keeping for each cut the set of depths that can be had there. The table says that after a bounded number
of letters (the search closes: finitely many states, none repeats without a landing) the set contains a home set h′. Stop at the first landing with at least r letters left: the rest is shorter, use P(h′).
If there is none, the word ends, either in the stretch before the first landing or with fewer than r letters after one. In both cases the table lists a last piece from one of the older cuts. ∎

Two points I looked at with care, both fine: (a) the depths in one set may come from *different* rings, but the finish picks one depth and then walks back through one chain; (b) "at least r left" is known in advance, since the tree is given.
Words shorter than r at the very start are in the table too.

## 3. Theorem 1

I made the table again with [`spine.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/spine.cpp) (381 s) and tested it with [`spine_ref.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/spine_ref.py), which shares no code with [`check.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/check.py).

| test | result |
|---|---|
| each ring and last piece from the definition, with its slot and depth | 305,487 rings, 2,319 last pieces, 0 wrong; at most 22 nodes, depth 0 to 4 |
| finite argument, every word | closes, r = 2, home sets {0,1}, {0,3}, {0,2,4}; longest stretch without a landing 46 spine nodes |
| all words with at most 12 nodes, whole trees | 12,712, 0 wrong |
| random and periodic words, whole trees | 1,000 to 300 nodes; 60 to 2,951 nodes; 0 wrong |
| spoiled tables ([`damage.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/damage.py)) | a wrong slot or depth is refused 6,000 times of 6,000; two nodes swapped, 2,901 of 3,000 |

The 99 swaps that pass still meet the definition when it is tested in full, so they are other valid lines (two leaves of one node, for example).
A threaded search writes another table each time, so counts differ from the write-up's (325,313 and 2,415); the home sets agree. The number 36 for "what changes at the tip" is a property of that table, not of the theorem.

**Not covered by my check:** the word "every" rests on the replay by a program. Two programs that share nothing now agree. No human-readable reason why the table closes is known.

## 4. Depth law

**Law.** Σ (2 − deg u) d(u) = (n + 2 + D²)/2 for every line with a throat. **Proved**, by the write-up's argument, which I redid:

1. Every bracket passes over the throat, so its ends are at distances d and d′ on opposite sides and its length is d + d′ − 1.
2. Add over the n − 1 brackets: Σ deg u · d(u) = (1 + … + (n − 1)) + (n − 1) = (n − 1)(n + 2)/2.
3. With l and h nodes on the sides, l + h = n and l − h = ±D: 2 Σ d(u) = l² + h² + n = (n² + D²)/2 + n.
4. 2 Σ d − Σ deg · d = (n² + D² + 2n − n² − n + 2)/2 = (n + 2 + D²)/2. ∎

*Example, 4 nodes in a path,* slots 0 3 1 2: throat between 1 and 2, d = 2, 2, 1, 1. The ends count 2 + 1 = 3 = (4 + 2 + 0)/2.

Nowhere is "tree" used, only n − 1 brackets of lengths 1 … n − 1. [`depth.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/depth.cpp), every line to 16 nodes: 15.8 million tree lines and 1,005 million lines with a cycle, 0 wrong.

**Two bare legs: exact form.** Let c legs be open, all already started, and let the older part only be moved apart. Lay K new leg nodes, K₁ below, K₂ above. Each leg alternates sides, so |K₁ − K₂| ≤ c.
The finished nodes have Σ (2 − deg) = 2 − c, so their share of the left side rises by (2 − c)K/2 up to a bounded amount; new inner nodes count 0; D stays bounded, so the right side rises by K/2 up to a bounded amount.
Hence *the depths of the c open ends together rise by (c − 1)K/2, up to a bound that depends on the old part and c only.* For c = 1 nothing is forced, for c = 2 it is K/2. ∎
This is about lines that keep the old part's order. It says nothing against laying the two legs in some other way.

**The remark that needs repair.** "An end that is not continued gets deeper by the number of nodes laid on its side" is right. "So with bounded depth all open ends must be continued again and again" does not follow: all new nodes may lie on the *other* side.
Smallest case, 3 nodes: `w v | u`, u joined to both (lengths 2, 1). Hang leaves on v, each new one into the throat on u's side. w waits for ever and stays at depth 1.
*Repair:* let every node have degree at most Δ. In a tree line with a throat every edge joins the two sides, so each side has at least (n − 1)/Δ nodes. So as n grows both sides grow without bound, and every waiting end sinks without bound. ∎ All tables in the write-up have bounded degree, so nothing else changes.

## 5. Theorem 2, and why no table is needed

**The table route holds.** [`comb_ref.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/comb_ref.cpp) lists *all* pieces of at most 10 nodes (2,912 lines) and takes the largest set of states from which every pair a, b can go on: 20 states, the write-up's 20. From the start only a = b = 1 is left over, and slots 1, 2, 3, 0 do it (lengths 2, 1, 4, 3).
That one piece has no throat, so nothing can be added after it.
Whole trees, every throat line as host and c on either side: hosts to 7 nodes with a, b ≤ 12 (22,896); to 10 nodes with a, b ≤ 8 (266,944); to 4 nodes with a, b ≤ 60 (54,000, to 244 nodes): 0 wrong.

**The formula.** Let S be *any* tree with N edges that has a graceful line with c on the last slot N. Give every node except c one leaf:

> a node on slot i goes to slot **2i**; its leaf goes to slot **2(N − i) − 1**; c goes to 2N.

*Argument.* Nodes take the even slots 0 … 2N, leaves the odd slots 1 … 2N − 1. Old edges double: lengths 2, 4, …, 2N. The leaf at slot i has length |4i + 1 − 2N|. For i = 0 … N − 1 the numbers 4i + 1 − 2N are 1 − 2N, 5 − 2N, …, 2N − 3; without sign they are 1, 3, …, 2N − 1, once each. ∎

*Example, combs of 2 and 2.* Path p₂ p₁ c q₁ q₂ on slots 3 0 4 2 1. Then:

```
slot    0    1    2    3    4    5    6    7    8
node    p1   p2'  q2   q1'  q1   q2'  p2   p1'  c
lengths c-p1 8, p1-p1' 7, p1-p2 6, p2-p2' 5, c-q1 4, q2-q2' 3, q1-q2 2, q1-q1' 1
```

For Theorem 2, S is the path of a + 1 + b nodes. Rosa showed that a path has a graceful line with *any* chosen node at an end. Turn the result round so that c is on slot 0, and put it into the throat of the host next to c (Huang, Kotzig, Rosa): v stays on 0. **So Theorem 2 is Classical in all but wording.**
The formula is the smallest case of the Δ₊₁ construction of Stanton and Zarnke (T a single edge); I read it as Theorem 2.19 of [Superdock's survey](https://arxiv.org/abs/1403.1564), and Rosa's path theorem as Theorem 2.3 there.
[`delta.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/delta.py): 852 whole trees with 2, 3 or 4 combs on c in random hosts, 0 wrong.

*What the table still gives:* a step-by-step build that never moves older rings, which the formula does not. *What the formula gives the notebook:* a leaf on every node is free. The number of combs on one node is then a question about the bare spider, and a trunk with side combs is a question about the bare trunk with bare side legs. For those skeletons in general I found no result.

"All trees with three comb arms, end of an arm on slot 0" follows either way (the third comb is the host).

**Trunk with side combs.** With all pieces to 14 nodes, the least number of trunk nodes m(a) for a = 1 … 24 is 3 2 2 3 2 2 2 2 2 3 3 3 3 3 3 3 3 3 4 4 4 4 4 4: as claimed. The turn (16 side, 2 trunk) exists, and 2⌊(a − 4)/16⌋ + **4** trunk nodes are enough for every a ≥ 4.

---

## 6. Literature: what each source says

*Opened* = I read the part named. *Abstract* = abstract or listing only. *Cited* = known to me only through another source or a search snippet.

**Closest to Theorem 1**

| source | what it gives | how I know |
|---|---|---|
| [Younso, subcubic lobsters, hexagon:2611.01156v1](https://hexagonmath.org/2611.01156v1), 27 Nov 2026 | Every lobster of largest degree ≤ 3 is graceful: bushes `()`, `(())`, `((()))`, `((()()))` in any order. Its Lemma 2 is the ring lemma, its ports 0 to 3 are our depths, its §3 a closed finite table (6,104 blocks, 278,215 states). Computer-generated, checked in Lean by `native_decide`, not peer reviewed. Leaves degree 4 open | opened, whole |
| a GitHub issue of Dec 2026 ("solved-conjectures" 59) | claims lobsters of largest degree ≤ 4, also by finite certificate | cited (search snippet); unverified |
| [Younso, *Every sufficiently large tree is graceful*, hexagon:2612.01789v4](https://hexagonmath.org/2612.01789v4) | if right, all but finitely many trees; no usable bound. [MathWorld](https://mathworld.wolfram.com/GracefulTreeConjecture.html): no human check of the whole argument | first page opened |
| [Gnang, arXiv:2202.03178](https://arxiv.org/abs/2202.03178) | claimed proof of the whole conjecture; not accepted | cited (Gallian) |

**Lobsters and k-distant trees**

| source | what it gives | how I know |
|---|---|---|
| [Gallian, *A Dynamic Survey of Graph Labeling*, 29th ed., Nov 2026](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6) | Lobsters in general and the conjecture for degree 3 are listed as open; no theorem on 2- or 3-distant trees as a class | opened, tree and α sections |
| Ng 1986; Wang, Jin, Lu, Zhang 1994; Chen, Lü, Yeh 1997 | special lobsters: at most two kinds of branch at the spine nodes (Ng, Chen et al.), even degrees (Wang et al.), firecrackers | cited (Gallian; Mishra and Panigrahi) |
| [Mishra, Panigrahi, Math. Bohem. 135 (2010)](https://dml.cz/handle/10338.dmlcz/140703) | many lobsters whose central nodes, all but one end, have even degree | opened, introduction and tables |
| Morgan 2002 | lobsters with a perfect matching | cited (Gallian, Krop) |
| [Krop, arXiv:1402.3994](https://arxiv.org/abs/1402.3994) | lobsters with an almost perfect matching | opened, whole |
| [Ghosh, arXiv:1306.2932](https://arxiv.org/abs/1306.2932) | lobsters whose spine nodes come in similar, linked or balanced pairs | opened, §4 |
| [Luiz, Campos, Richter 2019](https://doi.org/10.1016/j.dam.2019.05.004) | α-labelings for some lobsters of degree 3 | cited (abstract in a search) |
| Broersma, Hoede 1999 | a tree with a perfect matching is graceful if the tree with the matching contracted is | cited (Superdock, Gallian) |
| "uniform k-distant trees are graceful", Matematika 2013 | constant shapes along the spine | cited; host blocked |

**Spiders**

| source | what it gives | how I know |
|---|---|---|
| Huang, Kotzig, Rosa 1982 | **all trees with at most 4 leaves**, so all spiders with four legs; gluing at label 0 | cited (Superdock §2, Gallian) |
| Bahls, Lake, Wertheim 2010; Jampachon et al.; Panpa, Poomsa-ard 2016 | legs differing by at most 1; special classes; at most 4 legs longer than 1 | cited (Gallian) |
| [Dumitru, Nacu, hexagon:2612.05303v1](https://hexagonmath.org/2612.05303v1) | spiders with at most 11 legs of length ≥ 2; recent, not reviewed as far as I saw | opened, pp. 1–3 |
| [Shan, Zhong, arXiv:2605.14295](https://arxiv.org/abs/2605.14295) | one long leg, the others ≤ 2 | opened, 3 pages |

**Attaching pieces, transfers, finite states**

| source | what it gives | how I know |
|---|---|---|
| [Superdock, arXiv:1403.1564](https://arxiv.org/abs/1403.1564) | survey with arguments: products of Stanton–Zarnke and Koh–Rogers–Tan, Burzio–Ferrarese (also: every edge replaced by a path of k edges), gluing, Hrnčiar–Haviar | opened, §2 |
| Stanton, Zarnke 1973; Koh, Rogers, Tan; Burzio, Ferrarese 1998 | the originals | cited (Superdock) |
| Hrnčiar, Haviar 2001; Zhao 1989 | diameter ≤ 5; transfers move leaves between two nodes, no spine of any length | cited (Superdock, Gallian) |
| [Luiz, Campos, Richter 2020, 0-rotatable caterpillars](https://doi.org/10.1007/s00373-020-02226-0) | caterpillars with a perfect matching or of diameter 5 or 6: any node can carry 0 | cited (abstract in a search) |
| [Fang, arXiv:1003.3045](https://arxiv.org/abs/1003.3045) | all trees to 35 nodes; 39 unpublished | cited (Gallian, MathWorld) |

*Strength of the search:* Gallian's tree sections, MathWorld's pages on the conjecture, lobsters and spiders, eight title searches on arXiv, some web searches. Zenodo, Memorial University's archive (Morgan's thesis) and doi.org were blocked here. The 1980s and 1990s papers were not opened, and Ng and Wang et al. are the ones most worth getting. No finite-state or transfer-matrix work on trees was found except Younso's.

## 7. Which members of Theorem 1's family were known

**Known** (Classical unless marked):

* no bush deeper than leaves (`()`, `(())`, `(()())`, `(()()())`): caterpillars, Rosa;
* at most 4 leaves; diameter ≤ 5; the same bush at every spine node (product); every edge of a known tree subdivided equally;
* perfect or almost perfect matching; firecrackers; Ghosh's and Mishra–Panigrahi's patterns; caterpillars glued on at label 0;
* one 2-leg or 3-leg on a path: at most 4 leaves; one node of degree > 2: spiders with at most 5 legs;
* only `()`, `(())`, `((()))`, `((()()))`, any order: Younso 2026, not peer reviewed;
* every member to 35 nodes: Fang's computer check.

**Not found:** general words that use `((())())` or `(((())))`, or `(()())` or `(()()())` together with a deeper bush, outside the special patterns above. For example, members reaching distance 3 from the spine, with 5 or more leaves, no perfect matching and none of those patterns.
If the unverified degree 4 claim is right, what remains are words with `(((())))` that are not lobsters, or with `(()()())` inside the spine (degree 5).

How much of the family is that? [`known.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/known.py) holds every distinct member against all these classes, *leaving out* checks of small trees by computer:

| nodes | 11 | 12 | 13 | 14 |
|---|---|---|---|---|
| members | 183 | 410 | 880 | 1,962 |
| caterpillars | 110 | 214 | 398 | 771 |
| in no older class | 0 | 17 | 78 | 440 |
| nor in Mishra–Panigrahi / Wang et al. (I tested only the even degrees, so "perhaps") | 0 | 14 | 68 | 387 |
| nor in Younso's degree 3 | 0 | 2 | 46 | 255 |
| nor in the degree 4 claim | 0 | 1 | 18 | 102 |

* **Smallest member in no structural class found: 12 nodes.** The two that Younso's theorem also leaves out: `() () (()) (((()))) () (()) ()` (distance 3) and `() () () ((()())) (()()) () ()` (a lobster of degree 4). Both are graceful by Fang's check. Every such member to 14 nodes also splits at one node into two parts that my search can label for the gluing lemma, so a patient reader could settle each by hand.
* **Smallest member not covered by anything published that I found: 36 nodes** (40 if the unpublished check to 39 counts), for example
  `(()()()) (((()))) ((())()) ((())()) (((()))) ((())()) (((()))) ((())()) ((()()))`. Of 300 random words with 36 nodes, 279 fall in no class ([`big36.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/big36.py)); with 40 nodes, 287. I did not search for a gluing by computer at that size.

So: a result covering all of Theorem 1's family was **not found**, with a search of moderate strength. The method was found.

## 8. What I would change in the write-up

1. Cite Younso for the ring lemma and the finite table, where the claim is made. Replace "No literature search was made".
2. Drop the four-legged spiders from the summary, or mark them Classical.
3. Put the formula of §5 first and the comb table second; mark Theorem 2 Classical.
4. "Between w and x" in the ring lemma; "bounded degree" in the waiting remark; "36" as a number of one table.
5. A target the formula suggests: put the *leaves* aside and ask for lines of the bare skeleton with a chosen node at an end. Two bare legs cannot grow together in rings (§4), yet the doubled skeleton carries two combs of any length. The law blocks the route, not the trees.
