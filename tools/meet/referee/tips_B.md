# Referee B on [src/tips](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/tips/WRITEUP.md), sections 1 to 3

22 December 2026. Written without looking for or reading referee A's report. All code is my own, in [work_tips_B](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_tips_B); only the printed data (start lines, tables) come from the authors.

## Verdicts

| # | Statement | Verdict |
|---|---|---|
| 1 | Nest: K legs of 2 at depth 0 or 1, every K ≥ 1, v stays on 0; for t ≥ 2 exactly ⌊t/2⌋ lengths are too long | **NO GAP FOUND** |
| 2 | Added path of 2t + 1 nodes, q again at depth t; leaves on v at the far end | **NO GAP FOUND** |
| 3 | Pair swap, any set of legal d at once | **NO GAP FOUND** |
| 4 | a legs of 2 and b legs of 3 fit for a ≥ 7b/2 + 22, t = 0 or 1 | **GAP REPAIRED** (the text gives no argument for odd b or for the bound; §2 below) |
| 5 | A tip of H survives, any depth, any filling | **GAP REPAIRED**: false as worded for the tip y = q; true, and an "exactly when", for y ≠ q (§3) |
| 6 | Rows 1 and 2 of (B): bare leg of 2 (m ≠ 2, 3, 6), bare leg of 3 (m ≠ 1, 2, 5), every K ≥ 1 | **NO GAP FOUND** (uses 5 only for a tip other than q) |
| 7 | Rows 3 to 5 of (B): legs 5+3, 7+3, 3+3, and 4 to 10 | **NO GAP FOUND**, computer-assisted; I re-proved the t = 2 and 3 tables for every K my own way (§4) |
| 8 | A nest tip comes off alone exactly when 3 divides 2K + 2t + 1 | **NO GAP FOUND**; "exactly" is argued only one way in the text, the other way is in §3 |

Nothing is FALSE apart from the wording in 5. The hole the authors name (no argued tip when v has no bare leg and 3 does not divide 2K + 2t + 1) is real.

**The literature changes what the result is worth.**

* **As statements "this tree is graceful", all families in the table of (B) are Classical.** They follow from the gluing lemma of Huang, Kotzig and Rosa (1982) and older facts, for every m and every K, also for the "missing" m (§5). What is left is v on 0 together with a tip that comes off alone.
* **Depth 0 is Classical for legs of 2, and for mixes of a legs of 2 and b of 3 when a + b is odd or b ≤ 1, with no bound on a** (§5). The nested pairs themselves are printed in [Shan and Zhong, arXiv:2605.14295](https://arxiv.org/abs/2605.14295), proof of Theorem 4 (May 2026).
* **Not found:** the nest at depth 1, the pair swap, and any statement about a tip coming off alone. Strength: moderate (§6). The write-up should say this instead of "no literature search was made".

## 1. What I ran

| Program | What it tests, from the definitions | Result |
|---|---|---|
| [hosts.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_tips_B/hosts.py) 11 | every diagram with such a gap, 2 to 11 nodes (7,595), every q at depth 0 or 1, K = 1 to 5: 151,800 fillings; for every leaf, comes off before against after | wrong 0; the exact rule of §3 wrong 0 |
| [hand.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_tips_B/hand.py) | nest to K = 1500; added path to t = 59; nest tips to K = 199; 4,152 pair swaps with several d; 3,904 mixes with b ≤ 60 at and above the bound | wrong 0 |
| [big.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_tips_B/big.py) 400 1 | 400 random hosts of 6 to about 200 nodes, K to 1000 and random mixes: 3,182 fillings to 2,164 nodes, 70,102 tips | wrong 0 |
| [starts.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_tips_B/starts.py) | the six printed starts, every line of `tipstarts.txt`, the path lengths reached; 3,000 random whole trees to 389 nodes, shape and tip checked | wrong 0; the table of missing m agrees in all 9 columns, and 5+3, 7+3 miss none, 3+3 misses 1, 2, 3 |
| [deep.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_tips_B/deep.py) | fillings at t = 2 for every K ≥ 3 and t = 3 for every K ≥ 4 | wrong 0, no K missing |
| [classical.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_tips_B/classical.py) | §5: trees built by gluing only | 1,452 with one bare leg, 6,075 with two; wrong 0 |

I expected to break the tip lemma at a tip next to q, and the odd case of the mix at small sizes. Only the case y = q broke.

## 2. Statement 4, the argument in full

Write M = 2a + 3b. A swap turns three legs of 2 into two legs of 3, so b/2 swaps are needed for even b.

**Even b.** Start from the nest with (a + 3b/2) legs, s = M + 2t + 1. Legal d are the odd d ≡ s (mod 4) with d ≥ t + 1 and 5d < s. The first is at most 3 (at most 5 if t = 1), so the (b/2)-th is at most 2b + 1, and 10b + 5 < 2a + 3b + 1 suffices, that is 2a > 7b + 4.

**Odd b, t = 0.** Now M is odd; put s = M. Take the nest on slots 1 to s − 1 with sum s (s − i with i, lengths 1 to s − 1). Remove the leg 2, s − 2; it frees the lengths 2 and s − 4. The slot s and the length s are new. Put in the leg s, s − 2, 2: slots s, s − 2, 2, lengths s, 2, s − 4. That is one leg of 3. Now do (b − 1)/2 swaps with d ≥ 3. They never want the removed leg: for d ≥ 3 and 5d < s neither d, 3d nor s − 2d equals s − 4. The last d needed is at most 2b, so 7b < 2a suffices.

**Odd b, t = 1.** Put s = M + 2 (odd) and h = (s − 1)/2. Take the nest on slots 2 to s − 2 with sum s, lengths 1 to s − 3. The slot s − 1 and the length s − 2 are new. Remove the pairs with i = 2, 3, 4, and near the middle the pairs with inside lengths 1, 3, 5 (h even) or 1, 3, 7 (h odd). Put in

    2, s−1            lengths 2, s−3
    3, s−3            lengths 3, s−6
    s−4, 4            lengths s−4, s−8
    h even:   h, h−1        h+2, h−2, h+3        s−2, h+1        lengths  h, 1 · h+2, 4, 5 · s−2, h−2
    h odd:    h−1, h        h+1, h−3, h+4        s−2, h+2        lengths  h−1, 1 · h+1, 4, 7 · s−2, h−3

The slots are those removed plus s − 1. The lengths removed are 2, s − 3, 4, s − 4, s − 6, s − 8 and, for h even, h, h + 2, h − 2, 1, 3, 5 (for h odd, h + 1, h − 1, h − 3, 1, 3, 7); with s − 2 added, these are exactly the lengths listed. For s ≥ 25 the places do not collide. In all, six legs of 2 become five legs of 2 and one of 3. The other (b − 1)/2 swaps use d ≥ 9. Then s > 45, d and 3d are below 3s/5 < s − 8 and are not 1, 3, 5, 7, and s − 2d lies strictly between 7 and s − 8. So no swap wants a removed pair. The last d is at most 2b + 6, so 2a > 7b + 28 suffices for b ≥ 3; for b = 1 only s ≥ 25 is needed, that is a ≥ 10.

All three bounds follow from a ≥ 7b/2 + 22. ∎ The statement could be sharpened to a > 7b/2 + 14.

## 3. Statement 5 and 8, repaired

**Tip lemma.** Let H have v on 0 and a gap under all its arcs, q at any depth, and put any filling of at least one leg on q into the gap. Let y be a leaf of H, y ≠ q. *Then y comes off alone afterwards exactly when it did before and does not stand strictly between q and the gap.*

*Argument.* All old arcs grow by the same number M and lie above the same old slots, so among the old arcs the bracket rule for y reads as before. The arc of y is old, so it is longer than all M new arcs, and the rule asks that no new arc lies above y. New arcs run between q and the new slots. If y is not between q and the gap, none of them is above y. If it is, the first arc of every new leg is above y, and y no longer comes off. ∎

**Why y ≠ q must be said.** In every start the node q is itself a tip of H, and it does not "stand between q and the gap", so the printed sentence covers it. After the legs go in, q is not a leaf. Smallest case: H is one edge 0–1 with v on 0 and q on 1. None of the rows uses this tip, so rows 1 to 5 stand.

**Nest tips, the other direction.** Let the leg be f, g with f + g = s, f even, so g is odd. If f > g, the arc of g has length s − 2g, which is odd. The first arcs have all even lengths 2 to 2K, and the one of length e lies above g exactly when e > g. The rule needs "e > g exactly when e > s − 2g" for all these e. Both numbers are odd and below 2K + 1, so g = s − 2g and s = 3g. If f < g, the even length g − f + 1 is at most g − 1 and at most 2K; that arc is longer than g − f and does not lie above g, so g never comes off. The text gives the converse: for s = 3y the tip y does come off. ∎

**Order of the steps.** Path pieces first, then the leaves of v at the far end, then the legs. Each step keeps v on 0, the gap, the depth of q and the good tip.

## 4. Statement 7: why the tables at t = 2 and 3 hold for every K

In a class K = K₀ + Tn (T = 8 or 12) the slots of the patch and its lengths are linear in n. So are the lengths they must return: those of the removed pairs, the even numbers up to t, minus the even slots above 2K, which all lie in the lowest window. If two lists of k linear functions agree as multisets for k + 1 values of n, then a function f of the first list meets one g of the second list twice, so f = g; strike both and go on. So it is enough that the filling is right for n = 0 to k. I tested n = 0 to k + 1 for all 18 entries (k is 74 to 102), slot by slot and length by length, and each smaller K from [small.txt](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/tips/small.txt). This is a different argument from [check_block.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/tips/check_block.py). I did not check the entries for t = 4 to 9 (section 4 of the write-up).

## 5. The families are graceful by classical results

The tool is the gluing lemma ([Huang, Kotzig and Rosa 1982](https://arxiv.org/abs/2605.14295), read as Lemma 1 there and as Theorems 2.33 and 2.34 in [Superdock](https://arxiv.org/abs/1403.1564)): a tree with an α-labelling that has u beside the gap or on 0, and a graceful tree with w on 0, can be glued at u = w. If both have α-labellings, so has the result.

* **The short legs.** K legs of 2 with their centre on 0: Bahls, Lake and Wertheim 2010 (as quoted), explicit in Shan and Zhong, Theorem 4.
* **One bare leg on v** (rows 1, 2 and 5; any length of leg, any m, any K, any leaves). The tree without the short legs is a caterpillar with q at an end of its spine. It has an α-labelling with q on 0 (Rosa 1967). Glue at q. These trees are also lobsters.
* **Two bare legs a, b on v, not both 2** (rows 3 and 4). The path "leg, v, leg" has an α-labelling with v on 0 (Rosa 1977; only the middle of the path of 5 nodes fails). The caterpillar "v with its leaves and the path to q" has one with v on 0 and q beside the gap: the zigzag 0, m, 1, m − 1, …, leaves on top. Glue the two at v, then the short legs at q.
* **Legs of 3 mixed in, depth 0.** For an odd number of legs of 2 and 3 on one centre, Superdock's proof of Theorem 2.49 (Hrnčiar and Monoszova) puts the centre on 0. For b ≤ 1 Shan and Zhong, Theorem 4, does. If the host has v on 0 and q beside the gap, v stays there. So in these cases the bound a ≥ 7b/2 + 22 can be dropped at depth 0. For a + b even and b ≥ 2 I found no source I could open that puts the centre on 0: Bahls, Lake and Wertheim is quoted for "graceful" only, and gluing one leg in first does not help, since q then no longer stands beside the gap. There the pair swap adds something. **Observation:** all 12 such spiders with at most 20 edges have one ([centre0.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_tips_B/centre0.py)).

**What this does not give.** Gluing leaves v wherever it lands. The short way to v on 0 would be a host with v on 0 and q beside the gap. With a bare leg of a ≥ 2 nodes and no leaf on v this is impossible. By the tip identity ([Younso, 2612.01789v4](https://hexagonmath.org/2612.01789v4), Lemma 2) the depths of the two ends add up to (n + δ²)/2 − 1, n nodes, δ the difference of the two sides. With q at depth 0 the other end must be at the far slot n − 1. The arc of length n − 1 then joins it to v, so a = 1. My search agrees (a = 2 to 5, paths to 13 nodes). So depth 1, the case where I found no source, is what makes rows 1 and 2 work with v on 0.

## 6. Literature

| Source | How read | What it has |
|---|---|---|
| Gallian, [DS6](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6), 29th ed., 6 Nov 2026 | **opened**: tree section in full, part of the α section, word search for "path(s) of length 2" and "legs" | no entry hangs many paths of 2 or 3 nodes at one node of an α-labelled tree. Nearest: one path of length 2 on each of k different nodes, for ρ-labellings (Barrientos and Minion) |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) | **opened in part** (§2.1–2.2, 2.6–2.7, 2.9–2.14, 4.1, 5.1–5.2) | gluing; generalised banana trees; Thm 5.1: spiders by halving, centre on 0, so a leg uses 2y, y as in the good nest tip; Thm 4.1 needs all leaves at distance 3 |
| Shan and Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) v2 | **opened** (statements, proofs of Thm 2 to 5 as far as the labelling) | Thm 4: one leg of any length and any number of legs of 2, centre on 0; the legs of 2 are m − (2i − 1), 2i − 1, nested pairs. Thm 2 hangs *one long* path at a node off 0, not many short ones |
| Niu, arXiv:2605.02303 v1 | **opened**; the arXiv page now says **withdrawn**, so I use nothing from it | k legs of 3 and leaves, centre on 0 |
| Younso, [2612.01478](https://hexagonmath.org/2612.01478), [2612.01789](https://hexagonmath.org/2612.01789), [2611.01156](https://hexagonmath.org/2611.01156), [2611.01141](https://hexagonmath.org/2611.01141), [2612.01813](https://hexagonmath.org/2612.01813) | **fetched, word search and passages only**; see also the [earlier reading](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/younso_read.md) | adding one two-edge path r–x–y; long legs; lobsters of degree 3 (so K ≤ 2). 2612.01789 claims all large trees graceful, not peer reviewed. No nest at depth 1, no lone tip |
| Bahls, Lake and Wertheim 2010; Huang, Kotzig and Rosa 1982; Hrnčiar and Monoszova; Rosa 1967, 1977; Cattell 2007 | **through Superdock, Shan and Zhong, DS6 only** (publisher host blocked here) | as used in §5 |
| Burzio and Ferrarese; Koh, Rogers and Tan; Stanton and Zarnke | **through DS6** | every edge subdivided; products with a copy at *every* node. Not many legs at one node |
| Sethuraman, Jesintha and coauthors; banana trees, firecrackers, olive trees | **through DS6 and Superdock** | one root and arms of equal or almost equal depth; no second crowded node with a different path |
| Mishra and Panigrahi, [Math. Bohem. 135 (2010)](https://dml.cz/handle/10338.dmlcz/140703); Morgan; Krop | **abstract, snippet, DS6** | lobster classes; with a perfect matching all are graceful. May contain more of rows 1, 2 and 5; that would not change §5 |
| Barrientos, *Alpha graphs with different pendent paths*, EJGTA 2020 | **snippet only** | paths of different lengths on *consecutive* nodes of a base path |
| Dumas, *Almost all trees are graceful*, aiXiv 2612.03218 | **not found by search; only as cited by Younso** | completes two-edge pendant paths with one end fixed, by random matching. **The main unread risk for the depth 1 nest** |

**Strength: moderate.** Eleven web searches, nine papers fetched. Not opened: Koh, Rogers and Tan 1979 and later, Dumas, Lapierre and McGuinness 2015, Barrientos 2020, an extended-paths preprint on a Duke page (host blocked). "Not found" means not found in this search.

**Families of section 3, statement by statement**

"Graceful": every family is Classical by §5, so there is no smallest new tree. "v on 0 and a tip not on v that comes off alone": not found for any of them. In that sense the smallest members the construction reaches are:

| Bare legs on v | Smallest member (leaves on v, m, K) | Nodes |
|---|---|---|
| 2 | 1, 1, 1 (a spider); not a spider: 1, 1, 2 | 7; 9 |
| 3 | 1, 3, 1 (a spider); not a spider: 1, 3, 2 | 10; 12 |
| 5 and 3 | 0, 1, 3 | 16 |
| 7 and 3 | 0, 1, 3 | 18 |
| 3 and 3 | 0, 4, 3 | 17 |
| 4; 5; 6; 7; 8; 9; 10 | m = 1; 2; 1; 3; 2; 2; 1 with one leaf, K = 3 (K = 4 for the leg of 6) | 13; 15; 17; 18; 18; 19; 19 |

Up to 15 nodes the bare fact is already inside the computer check of W3 ([README §38](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#38-the-current-candidates-w3-r-and-the-legs-first-order)); what is added is every size. For K = 1 the trees are spiders, so "not spiders" in the write-up needs K ≥ 2.

## 7. Changes I suggest to the write-up

1. Top: "graceful for all these trees is Classical (gluing); the content is v on 0 and the lone tip". Credit Shan and Zhong, Theorem 4, for the nested pairs at depth 0.
2. Section 2: say which mixes at depth 0 are Classical; add the argument of §2 above for odd b.
3. Section 3: "a tip of H **other than q**"; use the "exactly when" form.
4. Say K ≥ 2 where "not spiders" is claimed.

## Commands

    cd tools/meet/referee/work_tips_B; T=../../../../src/tips
    python3 hand.py; python3 hosts.py 11; python3 big.py 400 1
    python3 deep.py $T/table.jsonl $T/small.txt; python3 starts.py $T/tipstarts.txt $T/small.txt 3000
    python3 classical.py one; for a in 3 4 5 6 7 8; do python3 classical.py two $a; done; for a in 2 3 4 5; do python3 classical.py leg $a 13; done
    python3 centre0.py 20

Each takes under a minute except the last loop, about a minute and a half with four at once.
