# Lobsters with every spine pattern: both spine ends on chosen places (reader B)

**Statement T.** *Take a lobster in which every spine node is bare, or has one leaf, or has one leg of 2 nodes, and in which no three bare spine nodes follow each other. Let it have n ≥ 19 nodes. Ask for the first spine node on place p of its side and the last one on place q of its side (two different places, if that is the same side), where*
* *the smaller of p, q is at most 4, and*
* *if the smaller is 0, the larger is at least 5.*

*Then some [α-labelling](../../GLOSSARY.md#alpha-labelling) does it, unless the count mod 2 with forcing (§2) excludes the pair; an excluded pair is impossible. The same holds if p and q are both counted from the top of their sides.*

**Why it matters.** The spine may carry *any* pattern of leaves and legs, at every length, and both ends stand on chosen places. The induction behind it is plain: take a small block off both ends, or cut a piece off one end, and a shorter lobster of the same kind is left, asked for a pair of the same kind.

**Verdict: proof complete, my check passes.** Computer-assisted. By hand: the count mod 2 and which words it can touch (§2), the two tools (§3), the step from a word to one with 8 nodes fewer (§5). By program: finitely many ways of reading letters (§4), 259 words that the count touches (§5), the sizes 19 to 37 (§6). Each of these has at least two separate programs (most have three; see §6). The status word is for the helm to enter.

**Helm note, 26 Dec 2026.** A second referee read the new parts of this file ([`anyletters_onB.md`](../../tools/meet/referee/anyletters_onB.md)): the hand proof of the step for 47 nodes and more with its Lemma 2, the rule d = 5 only for q ≤ 11, the top-of-rest point (for which its report gives a short hand proof for all sizes) and the five repairs all stand. One sentence was repaired here and in §6 (which programs cover q ≥ 12). The statement is entered as **Proved** (computer-assisted) in README §43.

![one step of the induction, and the promised pairs](../../figures/lobster_anyletters.png)

First writer: [`ANYLETTERS.md`](../../src/lobster/ANYLETTERS.md). Referee A: [`anyletters_A.md`](../../tools/meet/referee/anyletters_A.md) (stands with repairs; where they went is in §7). My check: [`check_lobster_anyletters/`](check_lobster_anyletters/).

## 0. Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, letter | the spine read from one end: 0 = bare spine node (1 node), 1 = with a leaf (2 nodes), 2 = with a leg of 2 nodes (3 nodes) | 2 1 0: 6 nodes |
| class K | words over 0, 1, 2 without 0 0 0 | 2 1 0 0 1 |
| side, place, depth, top | the two colour classes; a place is a position 0, 1, 2, … on the own side; depth = (size of the side) − 1 − place; top = the place of depth 0 | on a side of 5 nodes, place 1 has depth 3 |
| α-labelling | the places fill both sides, and the n − 1 edge sums (place + place) are 0, …, n − 2, once each. Graceful numbers: the place on one side, n − 1 − place on the other; an edge with sum s has length n − 1 − s | path a – b – c: a, c on 0, 1 and b on 0 |
| pair (p, q); met | the first spine node on p, the last on q; some α-labelling does it | |
| pair of T | one of p, q is at most 4, and it is not "one is 0, the other at most 4"; both places exist, and differ if they are on one side | (0, 5), (1, 2), (3, 17); not (0, 4) |
| two-node, odd node | node with exactly 2 neighbours; with 1 or 3 | the middle of a leg is a two-node |
| excluded | §2 | |
| block | both ends x, y of a word x M y, on the lowest places and with the longest arcs | §3 |
| cut | a word taken apart into x and y between two letters | §3 |
| tool; rest | a block or a cut; the shorter word it leaves (M, or y) | |
| stretch | a part of the word that is 1 1 1 … or 2 0 2 0 … (starting with either) | |

## 1. It is enough to treat p ≤ q, p ≤ 4, counted from the bottom

*Inside out:* replacing every place by its depth changes a sum s to n − 2 − s, so an α-labelling stays one. *Backwards:* a word may be read from the other end. "Excluded" survives both (§2). So we may count from the bottom and take p ≤ q; call such a pair of T **normal**: p ≤ 4, p ≤ q, and q ≥ 5 if p = 0.

**Sizes.** *In a word of class K with at least 19 nodes a side has at least 6 nodes, and at least 7 if a spine end is on it.* (`check`, by listing all states to 60 nodes; a longer word contains such a word, with the same first end, and also one with the same last end, and a side only grows.) So **places 0 to 5 of a side with a spine end exist, and none of them is the top.** This is used all the time.

## 2. The count mod 2, with forcing

**Forcing.** *If the first (or last) spine node is a leaf on place 0, its neighbour is on place 0 of the other side. If that neighbour is a two-node, its other neighbour is on place 1.* The same with depths.

*Proof.* The edge with sum 0 joins the two places 0; it is the only edge of the leaf. The edge with sum 1 joins a place 0 to a place 1. It is not at the leaf, so it is at the neighbour, which has just one more edge. ∎

*Known* nodes: the two spine ends, and the nodes forced by them. **They are spine nodes of the first three or the last three letters.** Places forced twice would have to agree; for pairs of T at n ≥ 19 no conflict was ever met (`check`: 0).

**The count.** *In every α-labelling with sides of A and C nodes the places of all two-nodes add up to (A − 1)(C − 1) mod 2.*

*Proof.* Add the n − 1 sums. Each node counts its place as often as it has neighbours, so mod 2 the odd nodes remain: their places add up to (n − 1)(n − 2)/2. All places add up to A(A − 1)/2 + C(C − 1)/2. With n = A + C the difference is (A − 1)(C − 1). ∎

On one side, the places of the two-nodes have a known sum mod 2 if all two-nodes of that side are known, or if all its odd nodes are known (then take them from the sum of all places of the side). Otherwise nothing is used.

> **Excluded** = on both sides the sum over the two-nodes is known mod 2 in this way, and the total is **not** ≡ (A − 1)(C − 1).

By the count, an excluded pair is impossible.

*Turning.* Backwards: nothing changes. Inside out: the same nodes are forced, and with m two-nodes on side A and m′ on side C the total changes by m(A − 1) + m′(C − 1) mod 2. Counting the n − 1 edges at their ends on side A gives n − 1 ≡ A − m, so m ≡ C − 1; likewise m′ ≡ A − 1. The change is ≡ 2(A − 1)(C − 1) ≡ 0. ∎

**Lemma 1 (which words).** *If a word of class K with n ≥ 25 nodes has an excluded pair, then it is a R e, where a and e have at most 3 letters and R is a stretch.*

*Proof.* Take away the first three and the last three letters: at most 18 nodes, so at least 7 nodes, hence at least 3 letters, are left. None of their nodes is known. So neither side may have, among these letters, both a two-node and an odd node.
* A letter 1 puts an odd node on each side. A letter 0 is a two-node; a letter 2 has one in its leg. So if there is a 1, all are 1.
* Otherwise all are 0 or 2. A 0 is a two-node on its own side; a 2 puts odd nodes on its own side and a two-node on the other. Two neighbours 2 2 put both kinds on one side: impossible. Two neighbours 0 0 put a two-node on each side, so there is no 2, and all letters are 0: impossible with 3 letters. So 0 and 2 alternate. ∎

**Lemma 2 (four more letters).** *Let v be a word of class K that contains, anywhere, a stretch R of at least 11 nodes. Let v⁺ be v with R made 4 letters longer. Then v⁺ has 4 more nodes on each side, the first three letters, the last three letters and their sides stay, and for a place P that is not the top:*
1. *if also Q is not the top (in v): (P, Q) is excluded for v exactly if it is for v⁺;*
2. *if Q ≥ 1: (P, Q) is excluded for v exactly if (P, Q + 4) is for v⁺.*

*Proof.* Four letters 1 1 1 1 or 2 0 2 0 are 8 nodes, 4 on each side. R has at least 5 letters, and in a stretch it does not matter where 4 letters are put in. Put them in after the third letter of R: the first three letters of v stay. Put them in before the third last letter of R, which gives the same word: the last three letters stay. An even number of letters is put in, so their sides stay too.

*Known nodes.* P is not the top, so its end forces nothing from above, before or after. What is forced from below at P is the same. In (1) both hold for Q as well. In (2) the depth of Q is kept, and Q forces nothing from below, before or after. So the same nodes are known, on the same places or on places 4 higher.

*What is known about a side.* R contains at least two letters 2, or only 1s. Their leaves and leg nodes are never known. A 2 0-stretch has all its legs on one side: there it has odd nodes (leg ends), on the other side only two-nodes (leg middles). The new letters bring the same kind to the same side. A 1-stretch has, and brings, odd nodes on both sides. So "all two-nodes known" and "all odd nodes known" are true for v⁺ exactly when they are for v.

*The sums mod 2.* A place that moves by 4 keeps its parity. C(C − 1)/2 grows by 4C + 6, even. (A − 1)(C − 1) keeps its parity. ∎

## 3. Two tools

**Tool 1, a block.** *Let w = x M y, all three non-empty. Let x and y together have k nodes, and give them places such that on each side the lowest places are filled, the k − 2 edges inside x and y have the sums 0, …, k − 3, the first node of x is on p and the last node of y on q. Let the last spine node of x stand a places below the highest used place of its side, and the first spine node of y b places below that of its side. If M has an α-labelling with its ends on (a − 1, b) or on (a, b − 1), then (p, q) is met for w.*

*Proof.* Raise the places of M by the number of nodes of x and y on the same side: both sides are filled. The sums inside M become k, …, n − 2. Let the used places be u on the side of the last node of x and k − u on the other side, where M begins. If M begins on P, the joining edge has the sum (u − 1 − a) + (k − u + P) = k − 1 − a + P. In the same way the other joining edge has the sum k − 1 − b + Q. For (P, Q) = (a − 1, b) these are k − 2 and k − 1, for (a, b − 1) they are k − 1 and k − 2. ∎

**Tool 2, a cut** (Kotzig 1973, Lemma 5; **Classical**). *Let w = x y. Let z be the number of nodes of x on the side of its own last spine node, and g the number of nodes of x on the side of the last spine node of w. If x has an α-labelling with its ends on (p, z − 1 − d) and y one with its ends on (d, q − g), then (p, q) is met for w.*

*Proof.* Keep x and raise the places of y by the number of nodes of x on the same side. The sums of y become |x|, …, n − 2, and the joining edge has the sum (z − 1 − d) + (|x| − z + d) = |x| − 1. ∎

**Rules for using a tool.** A tool *works* for (w, p, q) if
* its rest (M, or y) has at least 19 nodes; the tool itself has at most 19 nodes;
* the pair asked from the rest is a pair of T: in particular **two different places if both ends of the rest are on one side**; and that pair is not excluded;
* for a block: q ≤ 11, and both places asked from the rest are at most 5;
* for a cut: d ≤ 4; also d = 5 is allowed if q ≤ 11.

The places asked exist: those at most 5 by §1, and q − g because q does. If a tool works, then (p, q) is met for w as soon as T holds for the rest, which is a shorter word of class K with at least 19 nodes. "A tool *fits*" means: all this, except that the pair of the rest may be excluded.

## 4. The step without parity

**Proposition A.** *Let w be a word of class K with n ≥ 38 nodes and (p, q) a normal pair. Then some tool from a finite list fits.*

*Proof, by program (§6).* Let X be the longest beginning of w with at most 19 nodes and Y the longest such end. Whether a tool fits depends only on p, q, on whether the two spine ends are on one side, and on the letters of the tool. A tool has at most 19 nodes in all, so with n ≥ 38 its two parts do not overlap in w (it does not matter if X and Y do), and its rest has at least 19 nodes. The letters of X and Y are free, except for 0 0 0; so there are finitely many cases. The program reads letters from both ends in all ways and stops a branch when a tool of the list fits. **No branch stays open.**

*Large q.* q is taken as 5, …, 29 one by one. For q ≥ 30 one case is enough: only cuts are used, and g ≤ 25, so q − g ≥ 5, and (d, q − g) with d ≤ 4 is a pair of T with two different places. ∎

There are 276 cases (p, q, same side or not); 1,096,214 branches are closed, by 1,446 cuts and 44,645 blocks. For q ≥ 12 only cuts are used, so only the beginning of w is read.

## 5. Parity

**Proposition B.** *Let w have n ≥ 38 nodes and let (p, q) be a normal pair that is not excluded. Then some tool works.*

*Proof.* By Proposition A a tool t of the list fits. If the pair of its rest M is not excluded, we are done. So let it be excluded. Then M is one of the words of Lemma 1, or has at most 24 nodes.

**(i) M has at most 46 nodes: by program.** There are 259 words of 19 to 46 nodes with an excluded pair of T (at 19 to 24 nodes found among all words, from 25 nodes on among the words a R e of Lemma 1). For each of them, each excluded pair, and each tool of the list that asks for this pair (a cut: with every q that leads to it), the program puts the tool around M, and looks at the word w and the normal pair (p, q) so made: 2,442,829 of them with n ≥ 38. 7,442 are excluded themselves. For **all** others another tool works.

**(ii) M has at least 47 nodes: take 8 nodes out.** By Lemma 1, M = a R e, and a, e have at most 9 nodes each; so R has at least 29. Take 4 letters out of R. This gives M⁻ (at least 39 nodes) and w⁻ (n − 8 ≥ 40 nodes). Let c be the size of the side of the last spine node in w⁻. *Each side of M⁻ has at least 17 nodes:* a letter 0 or 2 puts one node more on the side of its spine node than on the other, a letter 1 the same number on both, and neighbouring spine nodes are on different sides; so the two sides differ by at most 2 within a, by at most 2 within e, by at most 1 within the stretch, together by at most 5, and (39 − 5)/2 = 17. (The program finds 19.) So c ≥ 17. We compare (w, p, q) with (w⁻, p, q⁻), where

* *near case:* q ≤ c − 2, and q⁻ = q;
* *far case:* q ≥ c − 1, and q⁻ = q − 4. Then q ≥ 16 and q⁻ ≥ 12: **only cuts can fit, for w and for w⁻, and with d ≤ 4.** The depth of q⁻ in w⁻ is that of q in w.

*Down.* (p, q⁻) is a normal pair of w⁻. By Lemma 2 it is not excluded for w⁻ (R lies in w too). The tool t fits for (w⁻, p, q⁻) with the rest M⁻: in the near case it asks for the same pair, in the far case for (d, q − g − 4), where q − g − 4 ≥ (c − g) − 5 ≥ 12, because c − g is a side of M⁻. By Lemma 2 this pair is excluded for M⁻. So (w⁻, p, q⁻) is one of the pairs of (i), or, if M⁻ still has at least 47 nodes, of (ii), and by induction on the size some tool t⁻ of our stock works for it.

*Up.* We show that t⁻ works for (w, p, q). It takes i nodes from the beginning and j from the end, i + j ≤ 19.
* *It reads the same letters in w.* In w⁻ the part R⁻ has at least 21 nodes. So the beginning of w⁻ up to the end of R⁻ has more than 19 nodes, and it is also a beginning of w; the same at the end.
* *Its rest M″⁻ keeps at least 11 nodes of R⁻.* M⁻ has at least 39 nodes. Of its beginning, a or what t⁻ takes is missing, whichever is more; the same at the end. That is at most 9 + 19 = 28 nodes (each of the two is at most the larger of 9 and i, or of 9 and j).
* So the rest M″ of t⁻ in w is M″⁻ with a stretch of at least 11 nodes made 4 letters longer, **and the first three and the last three letters of the rest are the same.** So Lemma 2 applies to M″⁻.
* *Near case.* The pair (P, Q) asked from the rest is the same. P ≤ 5 is not the top. For a block Q ≤ 5 is not the top; for a cut Q = q − g has the depth of q in w⁻, at least 1. By Lemma 2.1 the pair is not excluded for M″.
* *Far case.* t⁻ is a cut with d ≤ 4, and it asks (d, Q) with Q = q⁻ − g from M″⁻ and (d, Q + 4) from M″. Q = 0 is impossible: (d, 0) with d ≤ 4 is not a pair of T. So Q + 4 ≥ 5: again a pair of T, with two different places. By Lemma 2.2 it is not excluded for M″. **This is why it matters that t⁻ is a cut: a block found for q − 4 would put the end on q − 4, and says nothing about q.** ∎

## 6. The base, and what is computed

**Proof of Statement T.** By §1 take a normal pair that is not excluded; induction on n. For n ≥ 38 Proposition B gives a tool that works; its rest has at least 19 and fewer than n nodes, so its pair is met by induction, and §3 gives (p, q). For 19 ≤ n ≤ 37:

**Proposition C (by program).** *Every pair of T that is not excluded is met, for 19 to 37 nodes.*

*Proof.* **19 to 25 nodes:** every word and every pair of T. A labelling of the smaller words comes from the joining rule, from turning, or from a list of labellings, each tested from the definition; from 19 nodes on also from a block around a shorter word. That is 83,466,258 pairs up to turning the word; 1,424 are excluded, none is open. **26 to 37 nodes:** as in §4, with tools of at most n − 19 nodes. Here branches stay open; each is filled in to all words of n nodes with this beginning and end. For each such word: a cut into two pieces of at most 25 nodes, or a tool that works, or a block around a word of at most 25 nodes, or a stored labelling. Rests that are excluded are treated as in §5 (i), for this n. ∎

| nodes | (word, pair) left by the open branches | excluded | by a stored labelling | open |
|---|---|---|---|---|
| 26 | 21,654,679 | 61 | 511 | 0 |
| 27 | 28,932,922 | 18 | 207 | 0 |
| 28 | 32,853,286 | 16 | 102 | 0 |
| 29 | 29,694,901 | 27 | 43 | 0 |
| 30 | 19,857,906 | 3 | 33 | 0 |
| 31 | 9,826,020 | 1 | 18 | 0 |
| 32 | 4,340,404 | 0 | 4 | 0 |
| 33 | 1,686,129 | 0 | 3 | 0 |
| 34 | 437,856 | 0 | 2 | 0 |
| 35 | 36,442 | 0 | 1 | 0 |
| 36 | 11,479 | 0 | 0 | 0 |
| 37 | 4,689 | 0 | 0 | 0 |

(The rest goes by exact pieces or by a block. The excluded pairs in this column are only those met inside open branches; the others turn up in the second part, as in §5 (i).)

**Who has computed what.**

| Fact | Writer ([`anyletters/`](../../src/lobster/anyletters/)) | Referee A ([`work_anyletters_A/`](../../tools/meet/referee/work_anyletters_A/)) | Reader B ([`check_lobster_anyletters/`](check_lobster_anyletters/)) |
|---|---|---|---|
| step, p and q in 1..4 (§4) | `core`; again `witness` | `stepA` | `check` |
| step, q ≥ 5 (§4) | `far` | `stepA` | `check` |
| words with an excluded pair (§5) | `parity`, `far`: 259 | `parityA`: 259 | `check`: 259 |
| parity part (§5) | `core`, `far` | `parityA` | `check` |
| base 19 to 25 | tables of `pairs` | `tabA`: 83,466,258 pairs, 1,424 excluded | `check`: the same two numbers |
| base 26 to 37 | `brute`, `base` | `baseA` | `check` |
| sizes of the sides (§1) | `sides.py` | in `stepA`, to 40 nodes | `check`, to 60 nodes |
| larger blocks | `larger_free.lst`, `larger_parity.lst` | `bigA.lst` | my own list, tested |

No computation is covered by one program only. The writer's far pairs and parity sweep had one program before the referee; now they have three, with one exception: for q ≥ 12 with d ≤ 4 the programs are `check` and the second referee's `far` (the writer and referee A allowed d = 5 there, which shows a weaker thing).

**The six open entries of `recheck.cpp`.** The writer's second reading of the writer's own tables has 6 entries at 22 nodes for which it has not yet found a labelling. **The proof here does not depend on them:** `check` never reads those tables. Every entry it uses comes from a labelling or a block tested from the definition, or from the joining rule and turning. Referee A's tables are also separate from the writer's.

**How my check works.** [`check.cpp`](check_lobster_anyletters/check.cpp) contains no search. It reads 233,386 blocks and 110,305 α-labellings, each with all its places, and tests every one from the definition. Then it does §1 sizes, §4, §5 (i) and Proposition C. It takes about a minute. The two lists were made by [`make.cpp`](check_lobster_anyletters/make.cpp), which borrows referee A's search routine, and referee A's block table and list of larger blocks as hints where to look; nothing made there is believed untested. `check.cpp` itself shares no code with the other two. Its base is organised differently: not every word of 37 nodes is run through, only those that the tools leave open.

**Tests** (no step rests on them):

| Test | Result |
|---|---|
| whole labellings written down by the two tools and tested from the definition: 160 words of 38 to 164 nodes (random; long stretches between odd ends; runs), every normal pair | 35,796 built, all right; 1,835 excluded; none missing |
| every word of 26 and of 27 nodes with every normal pair, without the reading of letters | 1,049,837 and 1,821,143 words; none open; the same 511 and 207 pairs need a stored labelling |
| §5 (i) for rests to 62 nodes instead of 46 (not needed) | 411 words, 4,667,873 (word, pair), none open |
| excluded pairs are impossible | none is met in my tables to 25 nodes |
| does the check notice errors? | two unequal places swapped in 28,636 blocks and 97,635 labellings: all refused. One block in 400 left out: 29,605 cases reported open |

## 7. The repairs of referee A, and where they are

1. *Different places on one side:* part of "pair of T" (§0), said again in §3.
2. *Why the first and last three letters of every rest stay:* §5 (ii), "keeps at least 11 nodes".
3. *Why q − 4 needs a cut:* §5 (ii), far case.
4. *19, not 20:* §3, rules.
5. *The tail theorem* (README §43, [`lobster_tails_26dec.md`](lobster_tails_26dec.md)): **T does not contain it.** For tails 2 0 2 0 … that theorem also promises (0, 4); T leaves (0, 4) out, and must: 0 0 1 0 0 2 0 2 0 2 0 2 0 (22 nodes) does not have it, and it is not excluded. In all other pairs that both speak about they promise the same, and "excluded" means the same (for tails the definition there is the one of §2, written for the side with the legs). T goes further in two ways: any letters, and 3 and 4 for the smaller place.

New here, not in either earlier text:
* *d = 5 is dangerous in the far case.* From (5, Q) with 1 ≤ Q ≤ 4 the step to Q + 4 leaves T. So cuts with d = 5 are used only for q ≤ 11 (§3, rules).
* *P ≤ 5 must not be the top of the rest,* or the forcing would change when 8 nodes are put in. It is not, because a side with a spine end has at least 7 nodes (§1).
* One threshold, 38 nodes, for all pairs; the base then covers all pairs to 37 nodes.

## 8. 19 is the right start

Below 19 nodes T is false. Pairs of T that are not excluded and still fail, by complete search ([`below.cpp`](check_lobster_anyletters/below.cpp)); words up to reading backwards, pairs up to turning inside out:

| nodes | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 to 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pairs that fail | 211 | 462 | 756 | 1,019 | 1,039 | 808 | 428 | 149 | 43 | 9 | 0 |
| words with such a pair | 46 | 83 | 139 | 240 | 352 | 408 | 279 | 120 | 37 | 8 | 0 |

(A word that reads the same both ways can count a pair twice.) **Observation**, n ≤ 25. At 18 nodes these are all:

| word | pair |
|---|---|
| 0 0 1 0 0 1 2 2 0 2 | (0, 5) |
| 0 0 2 0 0 1 2 2 2 | (0, 6), the example of referee A |
| 0 0 1 0 1 0 1 2 1 2 | (0, 8) |
| 2 0 0 1 2 1 0 1 2 | (4, 5) |
| 0 0 1 0 1 0 1 0 1 0 1 0 0 | (4, 6), (6, 4): one pair, read both ways |
| 0 0 1 0 1 0 1 2 1 0 1 | (6, 4) |
| 0 0 1 2 1 0 1 0 1 0 1 | (6, 4) |
| 0 0 1 0 2 0 2 0 2 1 | (8, 4) |

I looked for one sentence that covers the failures and found none: at 17 nodes 37 words of all kinds of beginnings fail. What can be said is that seven of the eight words at 18 nodes begin with 0 0, and that the failures die out quickly from 14 nodes on, by a factor of 2 to 5 for each node more.

## 9. In the literature

* **Existence** of α-labellings for these lobsters is not new: Luiz, thesis 2018, Thm 4.4; to 36 nodes Brinkmann, Crevals, Mélot, Rylands and Steffen 2012 by computer.
* **Consistency.** Brinkmann et al. 2012, Thm 1.1 is the count mod 2 without forcing. The lobsters 0 0 2 0 2 … 0 2 0 0 with an odd number of legs (7, 15, 23, … nodes) have no α-labelling. In §2: on the side of the legs there is no two-node, on the other side no odd node, so for k legs the total is k(2k + 1) and must be ≡ (2k + 1)·2k ≡ 0; for odd k **every** pair is excluded, and T claims nothing.
* **Method.** Tool 2 is Kotzig's. Of the five lobster papers read for [`literature_inner_25dec.md`](../literature_inner_25dec.md) §13 (Morgan 2005; Krop 2014; Mishra and Panigrahi 2006; Wang, Jin, Lu and Zhang 1994; Hrnčiar and Haviar 2001) none puts a chosen spine node on a chosen place, and none works with α-labellings. Their methods (a formula along a perfect matching; moving branches from the node 0) do not overlap with this induction. I relied on that reading, and made no new search. No claim of novelty beyond it.

## 10. Not checked

* I did not run the writer's programs or referee A's again, except `blocksA` (171,206 pairs of ends, 235,007,322 labellings, the numbers of the referee), whose table is used as a hint only.
* That the pair (0, 4) fails at 22 nodes (§7) is from the writer and the referee.
* The writer's Observations on pairs with both ends away from the extremes, and referee A's lead on them: not looked at.
* No new literature search (§9). Not in Lean.

## 11. Commands

`sh notes/proofs/check_lobster_anyletters/run.sh DIR` fetches the two lists from the scratch store (`lobster/lob_anyletters_B_blocks.gz`, `lobster/lob_anyletters_B_labels.gz`) and runs `check`: about 1 minute on 4 cores. `TESTS=1` runs the tests and §8 as well (about 2 minutes more). `MAKE=1` makes the lists anew (`blocksA` 11 minutes, then about 3). A second making from nothing gave other lists (212,783 blocks, 110,305 labellings), again with nothing open.
