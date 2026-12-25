# Referee A on INNER3.md: every inner node at slope 0.26 by a direct cut

**Verdict (25 Dec 2026).** [INNER3.md](../../../src/catpos/INNER3.md) is **an outline, not a proof for large n**. Its conclusion survived everything I threw at it: about 2 million pairs (inner node, place) on trees of 120 to 3,000 nodes, none left outside [Theorem U](../../../notes/proofs/wide_24dec.md). But **three lines of §§1 to 4 are false as written**. Two have a local repair. The third, the L0 line of §3, removes the hand argument for short X and with it κ, K and n₀ ≈ 112,000; a repair is visible, but only by program so far. The claim should stay **Conjecture**. Reader B should not start until §3 is rewritten.

The condition that ends the attempt has not been met: I found no family that all the layouts miss, when each layout is used with all its end choices.

| # | Line | False because | Repair |
|---|---|---|---|
| 1 | §1, row L1 of the table | too narrow: a family of words is missed at every size | allow the other end choices of M |
| 2 | §4, "1^k, which has no rule" | 1^k has a rule: p + q is always even | the stricter block lemma, which **closes** (below) |
| 3 | §3, "L0 works if a plus the threshold of its M is at most 1, in particular if a ≤ 0.22" | Y has only 1 − b nodes on R left, not 1 | right line: a + b + threshold ≤ 1, so L0 is sure only for a + b ≤ 0.22. The triangle and all constants after it fall; L1 in its other end choices fills the hole in every test |

Everything here grants A′-26 (**Conjecture**), Theorem U and Statement N, as the text does.

## 1. The three false lines

**Finding 1: the L1 row.** The table asks μ(M) ≤ x_s + β. That is only one way to fix the ends of M. With the printed conditions the words 1^a (0 1)^b 1^c (1 0)^d, v on step 2 and t = (R − 1)/2 or one less, are missed at every size I tried: 44, 98 and 100 of 6,000 samples near 300, 1,000 and 3,000 nodes. Example: lengths 246, 700, 322, 540, t = 728, 2,996 nodes. *Repair.* L1 also works with x_s + β ≤ 1 and the far end of M at depth at least μ(M); Y then pays for μ(M). The writer's own `direct_check.cpp` allows this; the table does not. (Two of the 44, which I called still open in my interim note, are the word 1^145 0, which belongs to Theorem U.)

**Finding 2: 1^k.** Write p and q for the places of the first and last spine node of 1^k. Every α-labelling of 1^k has p + q even (`parity_1k.py`, all labellings, k ≤ 7; for all k by the parity count of [aprime §2](../../../notes/proofs/aprime_24dec.md)). So moving a cut until a piece reads 1^k does not free it, and "the word has no bare inner step except perhaps v" does not follow. A second hole of the same kind: if the letters right of B read 0 1^m 0, then M and Y can contradict each other whatever B does. *Repair.* Ask the block lemma for windows B that are not followed by 0 1 1 1 … or 0 0 1 1 …, and with both ends leafed when B has no free bare step. This form closes over all surroundings (§3 below). The text then needs a new §4 built on it, with the count "two of the four values of c serve, at most one combination is missing" written out for each layout.

**Finding 3: L0 with short X.** Scale t to 1, with R = 2. Y is what remains after X, B and M. M holds t − c nodes of R, so Y keeps 2 − b − 1 = **1 − b** nodes of R. The last step of M is on one side and Y must hold, on the other side, the threshold of M and the nodes of X. That gives

> a + b + 0.26 (1 + H₁) ≤ 1,

where H₁ is the number of nodes of M on O. The text has no b. [`kappa.py`](../../../src/catpos/inner3/kappa.py) (line 11) and [`wall.cpp`](../../../src/catpos/inner3/wall.cpp) (line 16) carry the same slip, so "κ = 0.006", "slack 0.0959", "0.0092t" and "n₀ ≈ 112,000" have no basis. With the text's L0 line I reproduce its numbers: the three corners, slack 0.0959, slack 0.0143 at κ = 0.006, negative at 0.008.

*It matters.* With the right count and the printed conditions, the four layouts L0, L1, L2, L4 have negative room in the limit (about −0.014t). On real words along the worst curves (`words_y.py`) the printed conditions miss none of 56 pairs at t = 300, but **9 of 56 at t = 1,000 and 9 of 56 at t = 3,000**; for instance 4,651 nodes, R = 2,001, t = 1,000, v on step 211. With all end choices all 168 pairs are reached, every one by L1.

*What repairs it.* L1 with M's last step on place 0 or 1 and its first step on a place at least μ(M). Conditions: x_s + β ≤ m_s̄ − 1 − μ(M) and x_q + m_q + b_q ≤ y_q̄ − 1 (q = side of M's last step). With every end choice of the four layouts (`modes.py`) the least room found in the limit is **+0.017t** for |X| ≤ 0.97t; it falls to 0 at |X| = t, where S takes over. This is a hill climb over curves, about 2,900 climbs. It is **not** a proof: a climb gives an upper bound for the least room. A new case split by hand is needed.

## 2. Line by line

| Text | Verdict |
|---|---|
| §1 the eight orders | **hold**: every order built and tested from the definition (`t_lay.cpp`), 0 wrong labellings in every run; the last run had 4,336 |
| §1 conditions | L1 too narrow (finding 1). The layout **X \| B \| Y with X < B < Y**, used in §2 item 2, is **missing from the table** |
| §2.1 short X | rests on §3: open |
| §2.2 S; slack 0.22t | holds in the limit. Two edges are not argued: \|t − x_R\| small, and \|X\| within a constant of t (the text has 40 random surroundings). See §3 |
| §2.3 the sum argument for I | **holds in the limit**. "By about 3t" is the best case; the excess is at least 1.5t, which is enough |
| §2.3 "X too small to answer M" | the text only asserts it. Provable: R2 with M₂ empty, and if it fails, y_R < m₁_O and y_O < m₁_R force the mirror image to work. To be written out |
| §2.4 t bounded | holds, and more simply than written: U and I together for t ≤ 12, **I alone from t = 13 on** (§3) |
| v within 18 nodes of an end | **missing**. N needs 18 nodes, so X must be empty or labelled exactly. Closes by program (§3) |
| §3 L1, L2, L4 lines and the triangle | the inequalities hold as stated; the triangle uses the false L0 line |
| §3 L0 | **false** (finding 3) |
| §3 κ, K = 80, n₀ | **no basis** (finding 3). K was never derived; I got about 47 for the lower condition of L1 and 41 for the upper with \|B\| ≤ 46, the others not done |
| §4 | **false as written** (finding 2), repairable |
| §5 block lemma, one of 16 missing | **confirmed** by my own program |
| §5 U for t = 0, 1 "closes at 7 steps" | confirmed except all-leafed surroundings with a few bare steps next to v: 22 and 2 contexts stay open when both parities are asked. `small_t.cpp` asks both only if B has 6 bare steps or more, which the text does not say. On real words of this kind (138,880 pairs, to about 1,200 nodes) only Theorem U words are left |
| §6 | reproduced (§4 below) |

**The lines missing for a proof for large n**, in order of weight:

1. §3: a new case split with the right L0 line and the wider L1, by hand or by a certified (interval) search in the limit.
2. All bounded terms carried through §§2 and 3, giving K.
3. §4 rewritten on the stricter block lemma, layout by layout.
4. |X| = t up to a constant: the handover from S to L1, for all surroundings.
5. x_R = t up to a constant: the layout X < B < Y added to the table, for all surroundings.
6. v within 18 nodes of an end.
7. X too small to answer M.
8. t = 0, 1 in nearly all-leafed surroundings: say that both parities are needed there and why Theorem U takes the rest.

## 3. The finite lemmas, by my own programs

They share no code with the writer's. Blocks to 14 nodes come from complete search; larger ones are joined from those.

| Lemma | Result |
|---|---|
| Block lemma, the text's form (at most one of 16 missing) | **closes**: 0 open, 15 steps each side, windows to 45 nodes; 44 s |
| Block lemma, stricter form of finding 2 | **closes**: 0 open, 18 steps, windows to 46 nodes; about 10 min |
| U and I together, t = 2 to 12, all surroundings | **closes** for each t |
| I alone, every t ≥ 13, all surroundings | **closes**. So U for t = 13 to 17, open in the text, is not needed |
| v with 0 to 9 steps to its left, t = 0 to 24 and t large | **closes**, except the word 0 1 0 0 1^j 0, v on step 2, t = 1, which belongs to Theorem U |
| the same with 11, 13, 15 steps | closes on a 5% sample |
| X < B < Y with \|t − x_R\| ≤ 5 | **closes** at 10 steps; 6 to 16 **not closed** |
| handover S to L1 at \|X\| = t | **not closed** in the form I asked for (c = 7 to 10 only): 173,646 contexts fall to 207 at 14 steps and then grow. What remains has v with a run of leafed steps on its left and only leafed steps on its right. Real words of that kind: 17,390 pairs with t within 14 of \|X\|, **0 left** (`hand.py`), so I expect other values of c to close it |

"Closes" means that all surroundings were covered by the program, so each of these is a complete finite check with one program (two for the text's block lemma).

## 4. The direct cut on hard families

My checker (`direct.cpp`, `lay.h`) derives every condition afresh. B has at most 13 nodes.

| Test | Pairs | Left outside Theorem U |
|---|---|---|
| poor first part and rich last part, nearly all-leafed, many side switches, mixed stretches; 120 to 3,000 nodes; t small, near R/2, near \|X\| and x_R; v anywhere and in the first 20 steps | about 1.9 million, sampled | 0 |
| every pair of 25 words of 120 nodes (the rows of [THREE.md](../../../src/catpos/THREE.md)) | 56,351 | 0 |
| every pair of 10 words of 200 nodes | 63,831 | 0 |
| leaves at 120 nodes, those of the first and last step included, X may be empty | 33,148 | 0 |

The rows of THREE.md contain its **42 middle pairs near n/5**, so those are all reached.

*Room.* The amount that can be added to every threshold before a pair is missed, minimised by climbing: about 10 at 150 to 300 nodes, 36 at 1,000, 82 at 3,000. It grows with n, which is what a true statement for large n should look like. The slope 8/25 failed above a thousand nodes; nothing like that shows here.

## 5. Own lead: a better constant

Not reached, because the ground moved. If the room 0.017t of §1 is the true least room and the bounded terms come to about 50, then t ≥ 3,000 would do for short X, and by the text's own last step (R − t ≥ 1.78t) that means about 25,000 nodes in place of 112,000. Both inputs are estimates. The rooms measured above (36 at 1,000 nodes) say that the true start is far lower. What would lower it is reading the few hundred nodes round the tight corner exactly, not a better K.

## 6. What was not checked

* A′-26, Theorem U, Statement N: taken as given.
* Labellings of trees with thousands of nodes were not built. The layouts were built from small pieces and tested from the definition; at large n the size conditions, exact with parity, were checked.
* The least room in the limit is a climb, not a bound.
* K; the edge lemmas marked not closed; starts of 11 or more steps in full.
* The writer's `direct.cpp`, `hand.cpp` and `edge.cpp` were not read for further slips of the kind in finding 3.
* The samples of 1.9 million pairs are sampled, not exhaustive.

**Tables.** None kept; nothing is in the scratch store. The 25-node tables rebuild in about 4 seconds.

**Slips of my own, corrected.** I first excluded B of one step, then used joined blocks above 11 nodes only; both gave false counterexamples. `short_x.py` copies the text's L0 line and is kept only because it reproduces the printed numbers.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| place, depth | how many nodes of the same side lie below, or above, in the labelling | lowest node: place 0 |
| 1^k, 0 | spine letters: 1 a spine node with a leaf, 0 a bare one | 1^3 is a spine of 3 nodes with 3 leaves |
| X, B, M, Y | first piece, short piece with v, long piece, last piece, as in the text | |
| R, O | v's side and its size; the other side | |
| a, b | nodes of X on O and on R, divided by t | t = 1,000, X with 211 nodes on R: b = 0.211 |
| end choice | which end of a long piece gets a place (or depth) 0 or 1, and on which side; A′-26 then lets the other end be anything at least μ away | L1 has three |
| printed conditions | only the conditions in the text's table (`LIT=1`) | |
| room | how far the tightest size condition is from failing | 0.017t at t = 1,000 is 17 nodes |
| surroundings, window | the letters next to v on each side; the stretch taken as B | |

## Commands

```sh
cd tools/meet/referee/inner3_A; for p in *.cpp; do g++ -O2 -fopenmp -o /tmp/${p%.cpp} $p; done
/tmp/t_base; /tmp/t_lay 7 30 14                          # tables against complete search; layouts built and tested
python3 parity_1k.py                                     # finding 2
for T in 1000 3000; do python3 words_y.py $T | LIT=1 /tmp/one 13 0; python3 words_y.py $T | /tmp/one 13 0; done   # finding 3
python3 modes.py 150 .97; python3 short_y.py 20          # least room in the limit: every end choice; fewer end choices
python3 short_x.py 0 .006 .008                           # the text's numbers, with the text's L0 line
MISS=1 /tmp/blemma 6 20 900; MISS=1 STRICT=1 /tmp/blemma 6 20 900     # block lemma, two forms
/tmp/direct 5 200 400 13 10 3                            # hard families: FAM NLO NHI B SECONDS MODE (see the head of the file)
MAXN=40 /tmp/edges H 6 16 240; python3 hand.py 150 | /tmp/one 13 0    # handover at |X| = t
```

`smallt.cpp`, `ends.cpp`, `onlyi.cpp` and `climb.cpp` say in their first lines how they are called.
