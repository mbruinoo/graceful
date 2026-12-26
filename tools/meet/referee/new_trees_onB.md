# Referee on reader B: graceful trees by joining (26 Dec 2026)

**Verdict: every statement at review stands. No gap, no counterexample.** Two repairs of wording are needed, both outside the proofs (§1), and §8 gets stronger: the paper's own parity condition removes the lobsters of 19 and 20 nodes that B had to leave out.

| Statement of [`new_trees_B_26dec.md`](../../../notes/proofs/new_trees_B_26dec.md) | Verdict |
|---|---|
| Lemma 4 by hand (§5) | **stands**; every line checked, and every word of 19 to 40 nodes by my program |
| Theorem 4 with its table by n mod 8 | **stands**; every word of 19 to 30 nodes on real labellings: all 22,415,201 words, every promised place met, no forbidden place ever met |
| Lemma 3 and condition (M), (α) and (β) | **stand** |
| Theorem 2 with (ii) | **stands**; 600 rows |
| Theorem 3, exceptional node and d = G − 1 included | **stands**; 2,400 trees |
| Theorem 6 | **stands**; 560 trees with the ends on opposite sides at exactly 23 places (first run of this case), 391 on one side at 17 |
| §8, no tree in common with Lapierre and McGuinness 2015 | **stands**; account of the paper right (I read all nine pages). With the paper's parity condition: for every class K tree from 15 nodes on, and every caterpillar from 13 |
| Opening | **stands with a repair** (R1): it promises more lobsters than Theorems 3 and 4 give |

README §42 and §43.1 to 43.2 are taken as **Proved**. My programs: [`new_trees_onB/`](new_trees_onB/), written from the text before I opened `check_new_trees/`. Status words are for the helm.

## 1. Repairs

1. **R1, opening.** "A lobster with at most 3 edges at every node may stand between two trees much smaller than itself" is wider than Theorem 3, and the same goes for "lobsters may be hung by an end of the spine, with an exact list of exceptions". Needed: at least 19 nodes, no three bare spine nodes in a row, no spine node carrying a node with two leaves (class K has only leaves and legs of 2 nodes), and for Theorem 3 also condition (M). *Proposed:* "A lobster of README §43.1 (each spine node bare, or with one leaf, or with one leg of 2 nodes, no three bare in a row, at least 19 nodes; a short list of regular words aside) may stand …".
2. **R2, §8, last paragraph.** "a caterpillar with s ≥ |Y| may be joined to any node of H": right for the paper's Theorem 1.2, where |X| ≤ |Y| is assumed. Its Theorem 3.1 has no such assumption; there it must be s ≥ max(|X|, |Y|). (That Y moves up by the number of added edges and X stays is stated in both theorems, pp. 314 and 317, so "as reported" can go.)

*Small, no argument touched.* Lemma 4 (I): "apart from u and z, the letters are 0 at the odd numbers from 3 on" must also set b aside (the case … 2 1 follows two lines later). §10, "Not tested", can lose its first and last items (§3 here).

## 2. Lemma 4, line by line

* *Two parities for a.* {1, 2, 3, 4} without q keeps both parities. For q = 0 the depths work the same way, because the count survives turning inside out. a is never on an extreme place, so it forces nothing. T speaks about every pair used: the smaller place is 1 to 4, never 0.
* *When all four are excluded.* The first spine node has 1 or 2 neighbours, never 3. If the sum on a's side is read from the kind of node a is, a's place enters and one parity is free. What is left is exactly (I) and (II).
* *(I), (II).* I ran through every letter at even and odd number, the last three letters separately. The endings are exactly those listed; 0 0 2 0 2 … is 1 2 0 2 0 … as a tree.
* *The counts.* All seven rows recomputed, sizes of the sides included; the extreme places of … 2 1 0 and … 2 1 0 0 at both ends. Right.
* *An agreement B does not mention.* The words with no α-labelling at all (n ≡ 7 mod 8) are the family of README §43.3, 7, 15, 23, … nodes, found there by a different method.

| Program | What | Result |
|---|---|---|
| [`lemma4.cpp`](new_trees_onB/lemma4.cpp) | the definition of "excluded" against the table, **every word of 19 to 40 nodes** (5,537,933,377 words) | 0 wrong. A branch is closed as soon as some side has a two-node and an odd-degree node that can never be known; 31 words remain at each size. Without closing branches, 19 to 24 nodes, 793,517 words: 0 wrong. A forbidden place is excluded for *every* place of a |
| [`mcheck.cpp`](new_trees_onB/mcheck.cpp) | (M): (α) at 19 to 27 nodes, (β) at 25 to 27, every word; Lemma 3 for every pair of places at 19 to 22 | 0 wrong; 26,755,297 pairs |

## 3. On real labellings

| Test | Count | Result |
|---|---|---|
| Theorem 4, [`places.cpp`](new_trees_onB/places.cpp): every word of 19 to 30 nodes, every place of b | 22,415,201 words, 324,741,604 places met, 454,907 of them by direct search | promised and not found: 0; found and forbidden: 0 |
| of these rebuilt as whole labellings and tested | 33,292 | 0 wrong |
| Forbidden places by complete search, [`impossible.cpp`](new_trees_onB/impossible.cpp) | 13 searches; with turning inside out, every forbidden place of every exceptional word of 19 to 21 nodes | no labelling |
| Theorem 3, [`builds.cpp`](new_trees_onB/builds.cpp) | 2,400 trees to 143 nodes, 800 in α form; q = 0, 1, 2, 3, 4 and q ≥ 5, 400 each; 798 at the exceptional node; 267 with exactly 6 nodes of x′'s colour at d = G − 1; 697 with exactly 5; 315 with O and B together smaller than the middle | 0 wrong |
| Theorem 2 (ii) | 600 rows to 394 nodes, 300 in α form, 1,528 steps to a smaller piece; last piece with exactly 6 nodes of x's colour: 300, of which 100 at depth 5, the limit | 0 wrong |
| Theorem 2 (i) with lobsters of Theorem 4 (B: not tested) | 300 rows, 150 in α form | 0 wrong |
| Theorem 6, opposite sides, both places at least 23 from both extremes | 560 trees of up to 236 nodes, 280 in α form; middles of 94 to 106 nodes, all four corners; 78 middles needed a stack of 3 or 4 pieces | 0 wrong |
| Theorem 6, one side, 17 places | 391 trees | 0 wrong |
| Damage: y moved to another distance | 985 joins | 985 refused |

The table is met by cutting words in two (Kotzig's rule) from pieces of up to 18 nodes, and by direct search for what is left; so "met" rests on that rule except for the searched places and the rebuilt sample. "Forbidden" rests on the count mod 2 (§2), confirmed by complete search only where listed. The middles in Theorems 2, 3 and 6 are built by my own cuts, blocks and stacks, not by B's `find.cpp`. B's `run.sh` runs and reports nothing wrong.

*One slip of mine, the one B made too:* with y on the exact middle number of B, the α form needs y's side turned high. The text says so (Lemma 1, clause 2); my first program did not do it.

**The proofs of Theorems 2 (ii), 3 and 6** I followed step by step. The table of p is right: each pair (p, q) is one T speaks about, p ≠ q, and p is even where the exceptional node needs it. An exceptional node's side has odd size, so its depths are even too, and depth 6 needs 7 nodes, which "at least 6 and odd" gives. In Theorem 6 the places asked are exactly those of the 23-place theorem.
*A little more is true (my remark, one reader):* in Theorem 2 (ii) "s_i ≥ 6" is needed only if x_{i−1} was asked for its lowest place q = 0, that is d = G − 1. After another step by (ii), d ≤ 5 < G − 1 always, so p ≤ 4 and s_i ≥ 5 is enough there.

## 4. The paper of Lapierre and McGuinness

*Read:* all nine pages as images, the author's copy. B's account in §8 is right: Theorem 1.2 (p. 314) asks for a positive even number of added edges at every node of H, one node v₀ only positive; Theorem 3.1 (pp. 316–317) for at least 2(h − 1) at a spine node; the named strongly graceful trees are fans and trees of even or quasi-even degree sequence, all leaves on one level.

*The hand argument stands.* My own [`common_lm.cpp`](new_trees_onB/common_lm.cpp) (every word, x, S, with and without xy in H) gives the same: caterpillars, two words at 15 nodes, none at 16 to 21; class K, four words at 19, one at 20 (0 1 2 0 0 2 0 0 2 1 0 0), none at 21.

**The lobsters of 19 and 20 nodes.** B does not use one condition of the paper: in an even or quasi-even degree sequence every node between the root and the last level but one has an *even* number of edges. All five words fail it: each has two letters 2 too far apart for S to hold both spine nodes, and the one outside S has 3 edges and stands two levels above the leaf of its leg. With this condition the program leaves candidates only up to 12 nodes for caterpillars and 14 for class K (checked to 21 nodes, B's bound covers the rest). **So the claim of §8 holds for all of Theorem 4, from 19 nodes on.**

*By hand.* Beyond S a node other than x with 3 edges must stand one level above the leaves. So no letter 2 stands beyond S (its leg would end one level too deep), a side without x has at most 5 nodes (0 0 1 0), a side with x at most 6. If something hangs from S on the spine, the leaves are at distance at most 2 from S and the sides are smaller still. In all cases at most 17 nodes. (The program's bound is 14.)

As B says, the claim is about the strongly graceful trees the paper names. For another T someone proves strongly graceful, nothing is claimed.

## 5. Opening, idiom, credit

* *Idiom.* α-labelling, caterpillar, lobster, joined by an edge: the field's words. For a reader from outside say "maximum degree 3", and put the class into the opening sentence in place of "from the classes of README §42". "x takes a place" is explained in §1 and needed.
* *Credit.* The joining rule (Kotzig 1973, Lemma 5; Chen, Lu and Yeh 1997, Theorem 1) agrees with [`LITERATURE.md`](../../../LITERATURE.md) and is given where the claim is made. Add Van Bussel 2000, Theorem 3.5, named in our [library check](../../../notes/library_check_23dec.md) as a wider form of the rule. I did not re-read these sources, nor Luiz or Shan and Zhong.
* *Prior work.* "Not found in the sources searched" is the right strength. Luiz, Campos and Richter 2019 is still unread and should be named beside Theorem 4 as well as Theorem 5: it is about lobsters with at most 3 edges per node.

## 6. Limits

Class C from 14,000 nodes was not built. Theorem 6 was tested on samples. The corners of Theorem 3 at 19 to 60 nodes likewise. I read none of the cited proofs again.

Run: `g++ -O2 -std=c++17` on each file; `lemma4 19 40`, `lemma4 19 24 full`, `mcheck 19 27`, `places 30 j 12` for j = 0 … 11 (about 35 minutes on 3 cores), `common_lm 8 21`, `builds t2 1 600`, `t3 1 1800`, `t3 2 600`, `t2i 1 300`, `t6opp 1 40`, `t6opp 2 100`, `t6same 1 100`, `damage 1 1000`.
