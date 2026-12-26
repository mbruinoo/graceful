# Every place of every node, with one side up to two ahead (Theorem U₂)

**Theorem U₂.** *Let T be a caterpillar with n ≥ 16 nodes and at most 3 edges at every node. Walk along the path of all nodes that are not leaves and mark its nodes with exactly two neighbours, the two ends of that path aside. Suppose*

1. *no three marked nodes follow each other directly, and*
2. *the two sides of T can be named E and O so that in every stretch of that path the marked nodes on O exceed those on E by at most **2**.*

*Then for every node v and every place t of the side of v there is an α-labelling of T with v on place t, with one exception: if v is the only node of T with exactly two neighbours, v takes exactly the places 0, 2, 4, … of its side.*

**Status (25 Dec 2026): Proved**, with a computer-checked base: referee A attacked it ([report](../../tools/meet/referee/surplus2_A.md): stands, no repair) and reader B wrote the proof of record, whose check passes ([`surplus2_25dec.md`](../../notes/proofs/surplus2_25dec.md)). This file is the writer's working text; cite the proof of record. *(Status line updated by the helm.)*

It widens [Theorem U](../../notes/proofs/wide_24dec.md) (**Proved**), where the 2 is a 1. So every node of such a tree can get the number 0 in a graceful labelling, and any two such trees, joined by an edge between any two of their nodes, have an α-labelling (same proofs as Corollaries 1 and 2 there).

![where the tree is cut](../../figures/wide_cuts.png)

This page follows reader B's file for Theorem U, called **[B]** here ([`wide_24dec.md`](../../notes/proofs/wide_24dec.md)); words, notation, shapes I to IV, cuts and kills are those of [B] §§0 to 4.0.

## Words

| word | meaning | example |
|---|---|---|
| class U₂ | words without 0 0 0 whose sides can be named E, O so that in every stretch of the steps 2, …, L − 1: (0s on O) − (0s on E) ≤ 2 | 1 0 1 0 1 1 is in U and in U₂; 1 0 1 1 0 0 1 0 1 as well |
| surplus, free, wish, tight, demand, allowed, J(w, v) | as in [B] §0 and §2 | |
| miss | Q_y − P_x, the number that U2 limits | |
| margin | the 5 in "not on the first 5 places" | |

## 1. What carries over word for word

* **[B] §1** (inside out, joining rule, counting mod 2, zigzag, the exception): no class is used.
* **[B] §2**, with U₂ for U: a stretch of at least two letters of a word in U₂ is in U₂. The rest speaks about one word and uses only "no 0 0 0".
* **[B] Lemma 1** (one cut): it uses U1 to U5 and "no 0 0 0", not the surplus.

So the **Claim** *"J(w, v) holds for every w in U₂ with n ≥ 31 nodes and every v"* gives Theorem U₂ from 31 nodes on, as there; 16 to 30 nodes are checked place by place (§3). What is new: Lemma 2 (§2 here) and the computed part (§3).

## 2. A cut always exists

**Lemma 2 for surplus 2.** *Let w be in U₂ with n ≥ 65 nodes. For every node v there is a cut, or a cut of the mirror image, that meets U1 to U5, with |R_x − R_y| ≤ 8, and ≤ 6 if v is on O. If n ≥ 98, both pieces have at least 31 nodes.*

*Notation and first facts, against [B] 4.0.* (S) becomes **(S₂)**: a stretch inside 2 … L − 1 has surplus ≤ 2, with one end letter of w ≤ 3. In w (nodes on O) ≤ (nodes on E) + 4; with n ≥ 65 there are still at least 22 nodes on O and more on E, so "Room" stands. The table of misses, the kills K1 to K4 and K1′ to K4′, (Z), (F), the balance point c₀ and the mirroring, e and σ do not use (S). A cut with miss 6 is usable if x and y are free, (y, v) is not tight, and no kill applies.

I go through [B] 4.1 to 4.5. **"As in [B]"** means: the text there does not use (S) and I have read it again with that in mind. Everything that uses (S) is written out here.

### 2.1 v on E; v a spine node or s ≥ c₀ + 2 ([B] 4.1)

Now Y_e ≤ 3 and the cut at e has miss ≤ 6.

* **K1:** as in [B] (there Y_e ≤ 0 or Y_e does not enter).
* **Miss 6, not K1.** Then σ = 3, Y_e = 3: so e = c₀ − 1, σ₀ = 1, step e + 1 is leafed, b is a 0 on O, and at least two O-steps among e + 3, …, L − 1 are bare. So y is free, not tight at the right end by (F), and not tight near u (shape III or IV with v on E gives surplus ≤ 1). If x is free the cut is usable. *If not,* only a and e can be bare in 1 … e.
  - *s ≥ e + 3.* **Left cut at e + 1:** g = −1, miss 1 − sur(1 … e + 1) ≤ 3; z leafed; y is free by the two O-steps (they come after step e + 2, which is on E); no K3, K4 as before.
  - *s = e + 2 = c₀ + 1.* **Right cut at s + 1:** g = 3 − 2[s + 1], sur(x) ≤ 1 + [s + 1], miss ≤ 4. No K1′, as b = 0. No K3′, as s − 1 is leafed. If K2′: s + 1 is bare. **Then right cut at s + 2:** g = 3, sur(y) ≥ 3 − 1 + 0 = 2, miss ≤ 1; the left piece is free by step s + 1; no K1′; s = c − 2, so no K3′.
* **K2, K3, K4 with miss ≤ 5:** as in [B]. (Y_e ≤ 1 in K2 and K4 comes from the kill itself, not from (S).)

### 2.2 v on E, v the leaf of the O-step s = c₀ + 1 ([B] 4.2)

**(i) B and B′ have miss ≤ 5 and are both killed.**
* *K3′.* Cut A has miss σ₀ + 3 − [s − 2] + Y. With K2 at B, Y = 0; with K3, Y ≤ 1; with K1, s − 2 is bare. So the miss is ≤ 5 and A is usable as in [B], unless K1 holds at B and Y = 3. *That is impossible:* then some step of s + 3, …, L − 1 is bare, so K3′ needs step s + 1 bare; it is on E, so the stretch s + 2 … L would have surplus 4, against (S₂).
* *K3, not K3′.* Cut A′ has miss 5 − σ₀ − [s + 2] + X. With K2′ at B′, X = 0: usable. With K1′: s + 2 is bare, b = 1, Y = 0, the miss is 4 − σ₀ + X; usable if ≤ 5. *Otherwise X ≥ 2.* **A:** miss σ₀ + 4 − [s − 2] − [s − 1] ≤ 5; y is free by step s + 1; s = c + 3. K1 at A would mean a = 1 and bare steps s − 3, perhaps s − 4, s − 2, s − 1 only, so X = −1 + [s − 4] + [s − 2] − [s − 1] ≤ 1: no.
* *K1 and K1′; other pairs:* as in [B].

**(ii), (iii):** as in [B].

### 2.3 v on O, s ≥ c₀ + 2 ([B] 4.3)

The cut at e has miss σ + sur(1 … e) ≤ 6.

* **Miss 6, and y not free or (y, v) tight** (this includes K2 and K4). Then σ = 3, so e = c₀ − 1, σ₀ = 1, s ≥ e + 3; and sur(1 … e) = 3: a is a 0 on O and two O-steps of 2 … e − 1 are bare. **Left cut at e + 1 = c₀:** g = −1, miss 1 − sur(e + 2 … L). After step e + 1 only v and b can be bare if y is not free; if y is tight, it is tight at the right end (s ≥ e + 3), and only the run, v and b can be. So the surplus is ≥ −1 (≥ 0 by (F) in the second case), miss ≤ 2. x is free and a = 0: no K1. Step e + 2 is leafed: no K2; no K4, as x is free. K3 needs step s + 1 or s + 2 bare near the balance point: no.
* **Miss 6, y free and not tight:** x is free, K1 fails as a = 0: usable.
* **K1:** as in [B].
* **K2, or K4 with step e + 1 bare; not K1.** By K2: Y_e = 1 + [v is an interior 0] + (b), and b = 1 or v is an interior 0, so Y_e ≥ 1. By K4: Y_e ≥ 1 by (F). **Cut at e − 1:** miss σ + 2 − [e] − Y_e ≤ 4; y free by step e + 1; s ≥ c + 3. *If K1 holds there:* a = 1, step e − 1 is bare (perhaps also e − 2), nothing else in 2 … e − 1, and e is leafed by (Z).
  - *σ ≥ 2:* then c₀ = e + 1. **Left cut at e + 1:** g = −σ₀, miss σ₀ − (Y_e − 1) ≤ 1; x is free by step e − 1 and not of the form 1 … 1 0 0; step e + 2 is leafed; x free, so no K4; K3 needs step s + 1 bare near the balance point: no.
  - *σ ≤ 1, step e − 2 leafed.* **Cut at e − 2:** g = −σ − 4, x all leafed, miss σ + 4 ≤ 5; y is free by step e + 1, which is far from v's end; s ≥ c + 4.
  - *σ ≤ 1, step e − 2 bare.* **Cut at e − 3:** g = −σ − 4, x all leafed; sur(y) = −1 + 1 − 0 + Y_e ≥ 1, miss ≤ 4; y free by step e + 1.
* **K3; not K1.** s = e + 2 is an E-step, v its leaf; bare from s to L − 1 are s + 1 and perhaps s + 2; e = c₀ and σ ≤ 1. Y_e = [e + 1] + 1 − [s + 2] + (b) ≥ −1. **Cut at e − 1:** miss σ + 2 − [e] − Y_e ≤ 4; y free by step s + 1; s = c + 3. If step e + 1 is leafed, no step 2, …, e − 1 is bare (K3), so K1 fails: usable. If step e + 1 is bare, K1 would need step e − 1 bare; then e is leafed by (Z), and the stretch e − 1 … e + 3 has the bare O-steps e − 1, e + 1, e + 3 and no bare E-step (s = e + 2 is leafed), against (S₂): usable.
* **K4 with step e + 1 leafed; not K1:** as in [B].

### 2.4 v on O, v the leaf of the E-step s = c₀ + 1 ([B] 4.4)

* **B has miss 6.** Then σ₀ = 1 and sur(1 … s − 2) = 3: a is a 0 on O, two O-steps of 2 … s − 3 are bare. So x is free and K1 fails. If y is free and (y, v) is not tight, B is usable. Otherwise:
  - *y not free* (this includes K2): no step from s to L − 1 is bare. **B′:** miss 4 − σ₀ + Y ≤ 4; the right piece begins with a leafed step and has none bare but perhaps b; step s + 1 is leafed; no K3′, as two bare O-steps lie before s − 2 (K3′ allows only s − 1 and s − 2).
  - *(y, v) tight* cannot be: it is shape III, step s + 1 is bare and on O, step s is leafed, so the stretch 2 … s + 1 would have surplus 3, against (S₂). (Step s − 1 is on O too; bare, it would only add to the surplus.)
* **K1, K2 with miss ≤ 5:** as in [B].
* **K3; not K1.** *Step s − 1 leafed:* as in [B] (that was the only use of (S)). *Step s − 1 bare.* Y = 1 − [s + 2] + (b) ≥ −1. **A:** miss σ₀ + 3 − [s − 2] − Y ≤ 5; y free by step s − 1; s = c + 3. K1 would need step s − 3 bare; then s − 2 is leafed by (Z), and the stretch s − 3 … s + 1 has three bare O-steps and no bare E-step (s is leafed), against (S₂).

### 2.5 v the spine node of the O-step s = c₀ + 1 ([B] 4.5)

**(i) B and B′ have miss ≤ 5, both killed.**
* *K3.* As in [B]: only "s − 2 is leafed" used (S), and it is not needed. A′ has miss 5 − σ₀ + Y ≤ 5, s + 2 and s + 3 are leafed, s = c − 2. *K3′:* mirrored, as in [B].
* *K1 and K1′.* s − 3 leafed: as in [B]. s − 3 bare: s − 1 is leafed. *If s + 1 is bare,* as in [B]. *If s + 1 is leafed:* Y = 1 − [s + 3] ≥ 0. **Left cut after s − 4:** steps s − 1, s − 2, s − 3 add 2, 2, 0, so g = −σ₀ − 4; x all leafed; sur(y) = −1 + 1 + V + Y ≥ 0; miss ≤ 5; y is free by step s − 2; s = c + 4.
* *Other pairs do not occur:* as in [B].

**(ii) B has miss ≥ 6.** As in [B] up to: K2′ at A′. There step s + 1 is leafed, no step 2, …, s − 1 is bare, and a = 1 or V = 1. *V = 0:* as in [B]. *V = 1:* X ≥ −1. **B′:** miss 3 − σ₀ − X ≤ 4; step s + 1 is leafed; no K1′ as Y ≤ −3; no K3′ as s − 1 is leafed.

**(iii) B′ has miss ≥ 6.** *K1 at A:* as in [B]. *K2 at A:* s − 2 is bare, steps s − 1, s + 1, …, L − 1 are leafed, and b = 1 or V = 1. *V = 0:* as in [B]. *V = 1:* Y ≥ −1. **B:** miss σ₀ + 1 − Y ≤ 3; step s − 1 is leafed; no K1, as it gives X ≥ 0; no K3, as s + 1 is leafed.

### 2.6 Sizes

|g| ≤ 5 in 2.1, ≤ 8 in 2.2, ≤ 6 in 2.3 to 2.5. In a piece (nodes on O) ≤ (nodes on E) + 3 and (nodes on E) ≤ 2·(nodes on O) + 1. Let p have at most 30 nodes and let q be the other piece. *v on E:* p has at most 20 on E, q at most 28, so at most 31 on O: n ≤ 89. *v on O:* p has at most 16 on O, q at most 22, so at most 45 on E: n ≤ 97. So for n ≥ 98 both have at least 31 nodes, at least 10 on each side. ∎

*Test of the text* (not part of the proof): [`lemma2s2.cpp`](lemma2s2.cpp) is reader B's program with the changed branches; the test of U1 to U5 in it is B's.

| words of surplus ≤ 2 | pairs | U1 to U5 fail |
|---|---|---|
| all, 20 to 22 letters | 29,221,957 | **0** ([log](tables/lemma2s2.txt)) |
| random, 44 to 60 letters, 3,000 per length | 8,567,418 | **0** |
| random, 100 to 130 letters, 400 per length | 4,175,513 | **0** |

Every branch that is new in the text occurs. Five branches of my first draft never occurred; (S₂) forbids them, and the text now says so.

## 3. The computed part: 16 to 97 nodes

| nodes | what is asked | result |
|---|---|---|
| 16 to 30 | every node on every place, by search alone ([`small2.sh`](small2.sh): reader B's program with the class widened) | nothing missing except the parity exception ([log](tables/small2.txt)) |
| 31 to 33 | every wish ([`unify.cpp`](unify.cpp)) | 0 open (two pairs at 33 needed the longer search) ([log](tables/wide2_unify.txt)) |
| 34 to 64 | every wish, for the words that a cut does not settle ([`mid.cpp`](mid.cpp)) | 0 open (45 pairs at 38 to 44 and 72 at 45 to 49 needed a longer search; for one at 48 and one at 49 that was reader B's search; from 50 nodes on the first search met everything, and at 59, 61, 62, 63 and 64 nodes none was left after the finer cuts in `mid.cpp`) ([log](tables/wide2_mid.txt), [43 up](tables/wide2_tail43.txt)) |
| 65 | the same; one word has a node without a cut, 00101010101010101101111111111111111101 | 0 open: all 32,860 demands of all 65 nodes of this word met by search alone ([43 up](tables/wide2_tail43.txt), end) |
| 66 to 97 | there is a cut into two good pieces ([`fill.cpp`](fill.cpp), [`smallb.cpp`](smallb.cpp), [`window.cpp`](window.cpp)) | always ([rest](tables/wide2_tail.txt), [window](tables/wide2_window.txt)) |

At 15 nodes one place is impossible (0101100110, spine node of step 8, place 3 of 0 … 6; the same as for Theorem U), so 16 is the right start here too.
The pieces of 18 to 30 nodes carry a list of 21,513 unsettled pairs of node and word (`out/badU2.txt`, not in the repo; in the scratch store as `catpos/badU2.txt.gz`; rebuilt by `RUN3=1 BAD=out/badU2.txt out/unify 2 14 17 26 5 256` and `… 2 16 26 33 5 4096`); no such pair is ever used as a piece.

How the words without a cut were found ([`wide2_tail.sh`](wide2_tail.sh) runs all steps): up to 62 nodes `fill.cpp` goes through every word. From 63 nodes on it goes only through the words with a small or listed piece near the balance point; for the others the [window check](tables/wide2_window.txt) gives a cut.

*An error found at 65 nodes.* The first run called the open pair there "impossible". The cause was the program, not the tree: 64 sums fill a 64-bit number, and the mask (1 << 64) − 1 came out as 0. [`small2.sh`](small2.sh) now corrects the mask, which changes nothing below 65 nodes. The 46 labellings found for that pair were checked once more by separate code (sums 0 to 63 once each, every place of both sides once).

**One set of programs only.** Before the word Proved can be used, the table needs a second set. From 50 nodes on `mid.cpp` searches with reader B's routine; `mid.cpp` checks every labelling it gets again (all sums, the place of v and, from 51 nodes on, both wishes), but the second set should still have its own cuts and demands.

## 4. What it does not say

Nothing here covers three marked nodes in a row, a surplus of 3, or two leaves at an inner node. The Graceful Tree Conjecture stays open. No claim of novelty is made.
