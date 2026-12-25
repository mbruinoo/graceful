# Lobsters with at most 3 edges per node: which places can the spine ends, and all nodes, take?

**Found.** Ranges survive legs of 2 nodes. In a lobster whose branches are leaves or legs of 2 nodes, with no three bare spine nodes in a row:

1. **Every node takes every place** of its side in some [α-labelling](../../GLOSSARY.md#alpha-labelling), unless a count mod 2 forbids it: all such lobsters with 20 and 21 nodes (19,374 + 33,504 trees). Below that, misses die out: 203, 126, 24, 6, 1 at 15 to 19 nodes. **Observation** (n = 20, 21; samples at 24 to 60).
2. **Both spine ends at once, any two places**, unless parity forbids it or both ends are asked within 4 places of the same end of the labelling: all such lobsters with 19 to 25 nodes, one tree of 22 nodes excepted. **Observation.** This contains the analogues of N (far end alone) and A′ (one end on 0 or 1, the other from 4 on).
3. **For long lobsters** the joining rule carries a weaker range from short pieces to long ones: first end on place 0, 1 or 2, last end on every place q ≥ 0.36 n, checked by program at 64 to 95 nodes. **Observation**, one program, no second reader. A proof for all sizes was not reached; §5 says which base it needs.
4. **Lobsters with no α-labelling never stop.** One family, a leg on every second spine node, has none at 7, 15, 23, 31, 39, … nodes. This is parity (the theorem is **Classical**, Brinkmann et al. 2012, Theorem 1.1; the family is an application, §3).

Neither end condition of the [brief](../../notes/briefs/2026-12-25_lobsters_deg3.md) was met. No novelty claim; no literature search beyond the brief's was made.

![a lobster of 21 nodes with its two spine ends on chosen places; two lobsters with no such labelling](../../figures/lobster_places.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word | the [spine](../../GLOSSARY.md#spine) read from one end: 0 = bare spine node, 1 = with a leaf, 2 = with a leg of 2 nodes, 3 = with a node that carries two leaves (a "Y") | 0 0 2 0 0: 7 nodes, three legs of 2 nodes at one node |
| class K | words over 0, 1, 2 without 0 0 0 | 0 1 2 0 2 |
| side, place, G, H | the two colour classes; position on the own side, 0, 1, 2, … from the outer end; G = nodes on the side of the last spine node, H = the other side | |
| pair (p, q) | first spine node on place p, last one on place q; *met* = some α-labelling does it | (0, 7) in the picture |
| corner | p and q both below 4, or both within 4 of the top of their sides | (1, 3) |
| two-node | node with exactly two neighbours | the middle of a leg |
| excluded | impossible by the count mod 2 (or the balance rule), after forcing (§2) | |
| T | all prefixes of the words with an excluded pair | |

## 1. The tables

Expected answers were written first: [`scan_expected.md`](scan_expected.md). S0, S1, S2 and S4 came out as expected, to the sizes run. **S3 was too pessimistic:** legs cost nothing, q ≥ 4 is enough, as for caterpillars.

*Pairs.* [`pairs.cpp`](pairs.cpp): complete tables, joining rule first, then a search per missing pair. Every labelling found is tested from the definition.

| class K, nodes | words | pairs asked | excluded | not met, all in the corner except where noted |
|---|---|---|---|---|
| 19 to 21 | 127,576 | 6.5 million | 69,122 | yes |
| 22 | 115,940 | 6,916,194 | 62,616 | yes, except 0 0 1 0 0 2 0 2 0 2 0 2 0 with (0, 4) and its mirror: impossible |
| 23 | 201,120 | 13,099,210 | 108,556 | yes |
| 24 | 348,881 | 24,770,765 | 187,796 | yes |
| 25 | 605,201 | 46,607,600 | 325,480 | yes |

(Words are counted in both reading directions.) 60 corner pairs at 22 to 25 nodes are undecided; nothing outside the corner is. In the corner most failures are at places 0, 1, 2.

*Every node* ([`places.cpp`](places.cpp); words up to reversal; excluded pairs left out):

| nodes | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|
| trees | 1,243 | 2,164 | 3,719 | 6,465 | 11,155 | 19,374 | 33,504 |
| (node, place) missed | 203 | 126 | 24 | 6 | 1 | 0 | 0 |

The last one: 0 1 2 1 2 1 2 1 0, middle spine node on place 2 of 12. Places are asked for one half of each side; turning inside out gives the other. Random words of class K, nothing missed: 60 at 24 nodes, 60 at 30, 40 at 40, 24 at 50, 12 at 60. With Y allowed: 60 at 24, 24 at 40.

*Outside class K.*
* **With Y, no 0 0 0:** complete to 20 nodes (0 0 0 allowed: to 18). At 18 and 20 nodes the last spine node takes every place, except in words where parity binds; at 19 nodes the same, the words being those of 1s and 3s after a first 0 (one two-node: even places only). Pairs outside the corner still fail (278 with both ends at least 2 from the extremes at 20 nodes, 690 at 19, 1,375 at 18), so Y costs a few nodes, not the statement.
* **With 0 0 0:** at 18 nodes, and in the part of 19 that was run, a spine end misses at most the first and last place, and only at the end of a bare tail: the known tail exception (README §41).

**Which trees have no α-labelling?** All lobsters with at most 3 edges per node to 18 nodes, without 0 0 0 to 20 (class K to 25): trees at 7, 8, 9, 10, 10, 12, 15 and 23 nodes only. This agrees with Brinkmann et al.

## 2. Parity with forcing

*Excluded* is the mod 2 rule of [`aprime26_25dec.md`](../../notes/proofs/aprime26_25dec.md) §2, in the form: on each side the places of the two-nodes are known mod 2 as a sum if all unknown nodes of that side are two-nodes, or none is. One more fact makes it sharp here.

**Forcing.** *If a leaf stands on place 0, its neighbour stands on place 0 of the other side. If that neighbour is a two-node, its other neighbour stands on place 1; and so on along the path (0, 0, 1, 1, 2, 2, …) as long as the last node reached is a two-node.* Reason: these nodes have used the sums 0, …, k − 1; all but the last have no free edge, and an edge between two unused places has a sum above k. So sum k must be at the last node. The same from the top. (Complete argument, one hand, not refereed; no table entry contradicts it.)

**Shape of the words that parity can bind.** *Up to 3 steps at each end, such a word is 1 1 1 … or 2 0 2 0 ….* Reason: forcing reaches at most the first three steps, since 0 0 0 is absent. Let the steps between be unknown. A 1 puts a node with three neighbours on its own side and a leaf on the other, so neither side may have an unknown two-node: only 1s. Without 1s, 0 0 would make both sides two-nodes only, so no 2, and then 0 0 0. And 2 2 puts a two-node and a node with three neighbours on one side. So 0 and 2 alternate. (Same status; in the tables to 25 nodes no other word occurs.)

A lobster with a leg is therefore almost always free of parity: the middle of a leg is a two-node with an unknown place.

## 3. The family with no α-labelling

0 0 2 0 2 … 0 2 0 0 with k legs has 4k + 3 nodes: 2k + 2 on one side, none with two neighbours, and 2k + 1 on the other, all two-nodes. Their places sum to k(2k + 1). The rule needs this to be ≡ (2k + 1)(2k) ≡ 0 mod 2. So for odd k there is no α-labelling.

So the failures are **not** a finite list of local shapes; they are this parity family plus trees of 8, 9, 10, 10, 12 nodes. Cutting one leaf off the family, or a word 0 0 1 2 0 2 0 …, gives lobsters where a spine end misses only the two extreme places (24, 25 nodes).

## 4. The cut lemma for lobsters

Same joining rule as for caterpillars. Cut w = x|y, z = last step of x, u = first of y, P = nodes of x on the side of z, G_x = nodes of x on the side of the last step:

> (w, p, q) is met if for some d: (x, p, P − 1 − d) and (y read backwards, q − G_x, d) are met.

What changes with legs: a step 2 adds 2 nodes to its own side, so along the steps on side G the count G_x grows by 1, 2 or **3**. Cutting after the last step on side G with G_x ≤ q gives c = q − G_x ∈ {0, 1, **2**}. So the statement carried must allow p ∈ {0, 1, 2}. The tables do.

**Cut lemma.** *Let μ(m) be a first good place for pieces of m nodes (p ≤ 2). If x and y are outside T and P − 1 − μ(|x|) ≥ d ≥ μ(|y|) for some d that is a place of u, the pair is met.* So with μ(n) ≥ μ(|x|) + μ(|y|) + 3 one value of d is always left. Words of T need a second cut.

**It was run, not only written** ([`induct.cpp`](induct.cpp), [`far.cpp`](far.cpp)). A long word is known only by the sizes of its two sides; the program looks for a word that escapes every good cut, follows words of T letter by letter, and accepts a place only if none escapes.

| sizes | how | first end on 0, 1, 2; last end on every q ≥ |
|---|---|---|
| 26 to 29 | every word ([`lift.cpp`](lift.cpp)), one cut into exact pieces, search for the rest | 6 |
| 30 to 32 | the same | 7 |
| 33, 34, 35 | the same; 149,321,296 words at 35 | 8 |
| 36 to 39 | sizes only, no search | 11 |
| 44, 50, 56, 60, 63 | the same | 14, 17, 20, 22, 22 |
| 64 to 95 | the same, only the statement q ≥ ⌊0.36 n⌋ carried | 0.36 n, no failure |
| 96 to 110 | the same | no failure at 97 to 103; fails to close at 96 (one case) and at 104 to 110: the constant 3 is used up |

"Fails to close" is about the method; no lobster with such a miss is known. Excluded pairs are left out throughout. At 26 to 35 nodes about 2 million pairs had to be searched and every one was found.

## 5. What base a proof needs

* The loss is a constant (3, or 4 with parity) at each cut, so the slope is about (first good place + 4) / (size of the shortest piece). The hand argument needs a slope below 1/3, because a side can have only a third of the nodes.
* q ≥ 4 at 25 nodes gives 8/25 = 0.32, but it must hold at **all** sizes from 25 to about 50, so that a long word can always be cut into two such pieces. We have 4 to 25 nodes, then 6, 7, 8. The jump to 11 at 36 nodes and the slope 0.36 come from exactly this gap.
* Listing cannot fill it: the number of words grows by 1.735 per node. Two ways that might: merge prefixes with equal behaviour (tried in [`walk.cpp`](walk.cpp): 4.6 million states at 30 nodes, too many as it stands), or let a word be served by exact pieces of up to 35 nodes instead of 25.
* The places where the size method is stuck near slope 0.36 all end in a long tail 2 0 2 0 2 0 …. That is a two-parameter family; a hand-made statement for this tail may be the cheapest step. Not tried.

**Conjecture (lobster ends).** *In class K, from 23 nodes on, every pair (p, q) outside the corner is met unless excluded.* Evidence: §1.
**Conjecture (lobster places).** *In class K, from 20 nodes on, every node takes every place of its side unless excluded.* Evidence: §1. It would give a yes to the question of Brinkmann et al. for class K.

## 6. Luiz's open questions

* **Question 4.3 (Brinkmann et al.):** no α-labelling exactly when parity forbids it, from 15 nodes on? For the lobsters listed above: **yes** (Observation; all lobsters 15 to 18 nodes, no 0 0 0 to 20, class K to 25). Not new information: their own search covers all trees of maximum degree 3 to 36 nodes.
* **Conjecture 4.2, Questions 7.2 and 7.3:** our notes do not quote them, and the thesis and the article could not be opened from here. **Not answered, not compared.** The same for the exact wording of "Y-leg" and "forbidden ending": I read Y-leg as the letter 3. The family of §3 has the ending 2 0 0 at both ends, which fits "at most one forbidden ending", but that is a guess.

## 7. What was not checked

* One writer, one search core ([`solve.h`](solve.h)). [`agree.cpp`](agree.cpp), which shares no code with it, agrees on all 142,912 pairs at 2 to 14 nodes. The larger tables, `lift`, `induct` and `far` have no second program and no referee.
* "Impossible" rests on complete searches by that one core.
* No whole labelling was built from the size method at 36 to 95 nodes; the random lobsters of §1 at 40 to 60 nodes were labelled by joins and search, separately.
* Y and 0 0 0 beyond 20 and 18 nodes; inner nodes beyond 21 nodes except samples.

## 8. Tables and commands

Scratch store: `lobster/lob_pairs25.tgz` (exact pair tables, class K, 1 to 25 nodes), `lobster/lob_L25_missing.gz`, `lob_Y20_missing.gz`, `lob_all18_missing.gz` (what is not met), `lobster/lob_long.tgz` (26 to 63 nodes and logs). The missing lists and tables predate the full form of the forcing rule; this changes no "met". The 20-node run of `places` first printed 2 misses under the older rule; the full rule excludes both, and the re-run gave 0.

```sh
cd src/lobster; for f in pairs places lift induct far again; do g++ -O2 -march=native -pthread -o $f $f.cpp; done; g++ -O2 -o agree agree.cpp
mkdir tab; DUMP=tab/L ./pairs 25 2 30000 L.txt 1            # 9 minutes on 4 cores; last argument 1 = no 000
./pairs 20 3 100000 Y.txt 1; ./pairs 18 3 3000000 all.txt   # with Y; with Y and 000
python3 endstat.py L.txt 19 C L; ./agree tab/L 14
python3 words.py all 21 2 no000 | ./places 12 1000000 4 1   # about 4 minutes
./lift tab/L 25 30 5 R30.txt 7 300000                       # sizes 26 to 35; at 35 about 10 minutes
LIFT=R DUMPR=dump63 ./induct tab/L 25 63 2; ./far dump63 63 36 100 0 64 110
```

Picture: [`lobster_places.py`](../figs/lobster_places.py).
