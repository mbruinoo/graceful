# The forked-tree theorems with the four deep branches (30 Dec 2026)

**Result.** The theorems of README 43.8 to 43.10 (not 43.8's "ends need no heavy stretch" addendum, and not the lopsided or
stacked lopsided junctions of 43.10, which were not redone) carry over to stretches made of d, g, i, j,
mixed freely with lobster stretches, one kind per stretch. 43.10 (balanced junctions) keeps every constant. 43.8 and 43.9
keep their constants under one new condition: at its junction, the stretch used for the small join starts with d or g
(or a colour count holds). The count that fails without it: **a bare node in front of i or j has no α-labelling**, at
any choice of places (7 and 8 nodes). No claim that the theorems are false without the condition.

**Status.** Computer-assisted through [`ends11_B_30dec.md`](../../notes/proofs/ends11_B_30dec.md) (Proved) and Statement D
(README 43.4), plus the small blocks of §2. Referee A, first pass: stands with small repairs, applied here
([report](../../tools/meet/referee/bricks11_A.md)). Not yet Proved: reader B has not written it. Not in Lean. No new literature search.

## Words

| word | meaning | example |
|---|---|---|
| lobster stretch / deep stretch | a path whose spine nodes carry lobster branches (letters 0, 1, 2, 3) / only d, g, i, j | 3 1 0 / d g j |
| deep branch d, g, i, j | a leg of 3 nodes; a node with arms of 1 and 2; arms of 2 and 2; a 2-node arm and a node with two leaves | 4, 5, 6, 7 nodes with the spine node |
| junction u, small block U | a bare node joining three stretches; u with the first m letters of one of them, labelled alone | u + d is a path of 5 nodes |
| side, place, depth | colour classes; position 0, 1, … on a side; depth = side size − 1 − place | |
| own, other | nodes a letter has of its spine node's colour, and of the other | d (2,2), g (3,2), i (3,3), j (3,4) |
| r(Z), o(Z) | nodes of arm Z of the colour of its node next to u, and of the other colour | u's colour is the "other" one |

## 1. What 43.8 uses about the letters, beyond Statement D

| fact used | lobster letters | d, g, i, j |
|---|---|---|
| most nodes in a letter (where a stretch is cut) | 4 | 7 |
| first letter's nodes of u's colour | at most 1 | 2, 2, 3, 4 |
| two first letters' nodes of the other colour | at most 4 | at most 7 |
| nodes per side of a piece | at least (n − 4)/3 | at least (4n − 2)/9 |
| which letters may stand at a cut | any that keeps the pieces mixed | any (no excluded pair) |
| small blocks u + 1 or 2 letters (43.8 §5) | 20 rows | §2 below |
| least stretch | 75 (mixed, ≥ 14 letters) | 29 (the piece left after U has ≥ 22) |

## 2. The small blocks (found by search, each tested from the definition; `table.cpp`)

"u on place d, last spine node x at depth δ."

* **u + i and u + j have no α-labelling at all.** u + i is three legs of 2 nodes; u + j is one of the five lobsters of
  43.7's exceptions.
* u + d and u + g: u on place 2 (its top) with δ = 0; u on place 0 with δ = 1 (d) or 2 (g); never u on place 1.
* u + two letters: u on place 3 exists for all 16 pairs; u on place 4 for all but **i d**.

## 3. 43.8 carried over

**Statement.** T as in 43.8; each stretch is a lobster stretch (mixed, at least 75 nodes) or a deep stretch (at least
29 nodes; in a tree with both kinds ask 75 of every stretch). Choices s(u), B(u) and the inequality
nodes(s) ≥ Σ (nodes(B(u)) + 22) as printed. **And** for each deep chosen stretch s = s(u): either (a) the branch of s at
the spine node next to u is d or g; or (b) s is chosen by u only and has at least 6 more nodes of the colour of its first
node (next to u) than B(u) has of u's colour. Then T has an α-labelling.

**Proof: what changes in §4** of [`long_arms_4_B_29dec.md`](../../notes/proofs/long_arms_4_B_29dec.md), for a deep S.
Let β1, β0 count B's nodes of the colour of b and of u, and σ0, σ1 count S's nodes of u's colour and the other.
* **m = 0** (new), used if σ1 ≥ β0 + 6: U = {u}, so d = p = δ = 0, A = S, and a goes on place β0, at depth ≥ 5.
* **m = 1**, otherwise, for first letter d or g: U = u + that letter with u on place 2, p = 0, δ = 0; a goes on place β1.
  The side of a in A has at least σ0 − 2 nodes. Since σ1 ≤ β0 + 5 and nodes(S) ≥ nodes(B) + 13, σ0 ≥ β1 + 8. ✓
* d is 0 or 2 and p = 0, inside the ranges (≤ 4) that (P) and (Q) need.
* **Cut.** The upper piece has at most nodes(B(u)) + 28 nodes, the lower at least nodes(B(v)) + 16 ≥ nodes(B(v)) + 13. ✓
  So "plus 44" stays. Lobster stretches keep the old table and m = 1 or 2; pieces of a deep stretch use ENDS11, of a
  lobster stretch Statement D. Both offer exactly the same requests, so nothing else looks at the kind.

**Without (a):** first letter i or j leaves only m = 0 (no u + i, u + j; u + two letters puts a on the same colour as
m = 0 does, so it adds nothing). Sizes alone give m = 0 when nodes(S) ≥ 9/4·nodes(B) + 14 (sufficient, not necessary:
a side of a deep stretch has at least (4n − 2)/9 nodes; referee A has about 4/3·nodes(B) + 14 when B is deep too). So
the printed "+22" does not give it: what sizes guarantee is short by a factor, not by a constant.
Three letters do not repair all words (u on the needed place would have to be very high for j j j; not searched).

**Not redone:** the "ends need no heavy stretch" addendum of 43.8 (Theorem D of `long_arms_short_B`).

## 4. 43.9 carried over, and it gets simpler

**Three arms (no size comparison, no "long arm").** Stretches X, Y at u, and a third part G that can put its root on
depth 0, 2 or 3 (any stretch of either kind, or any tree of 43.9's rules). X deep with at least 36 nodes, Y deep (≥ 22)
or lobster (mixed, ≥ 67). If X's branch next to u is d or g, the tree has an α-labelling. If it is i or j it has one
when o(X) ≤ r(Y) + 2 or r(X) ≥ o(Y) + 1.

*Proof.* Blocks listed lowest first; the far ends of stretches are free (any D pair). Cases, with X' = X without U's letters:

| name | when | blocks | places |
|---|---|---|---|
| I0 | r(X) ≥ o(Y) + 1 | G, u, Y, X | G root depth 0; Y root place 0; X root place o(Y) |
| II2 | o(X) ≤ r(Y) + 2 | G, U (two letters, u on place 3), X', Y | G depth 3; X' root place δ; Y root place o(X) − 3 |
| II1 | d/g, o(X) ≤ r(Y) + 1 | G, U (one letter, u on 2), X', Y | G depth 2; Y root place o(X) − 2 |
| I1 | d/g, o(X) ≥ r(Y) + 3 | G, U (one letter, u on 2), Y, X' | G depth 2; Y root place 0; X' root place r(Y) |

Each edge takes the sum between two blocks by 43.8 §3 (neighbours: place = depth; one skipped: add the skipped block's
nodes of that colour). For d/g, II2 and I1 cover everything. ∎ So with three deep stretches, **all of at least 36 nodes**, the only trees left open
are those where **all three** arms start with i or j at u **and** every pair has r(X) ≤ o(Y).

A lobster X that is a long arm, with deep or lobster Y and G, is covered by 43.9's own rule F, which asks of G and Y only
what any stretch gives.

**Arms on arms.** Rule S: a deep stretch of ≥ 22 nodes offers every place. Rule G: unchanged constants (≥ 44, ≥ B + 18)
for a deep Z starting d or g at u (or with σ1 ≥ β0 + 6): m = 0 as in §3, or m = 1 with u on place 0, δ = 1 or 2,
p = 2, a on place δ + β1 (σ0 ≥ β1 + 10 when m = 0 fails). Rule H: a headed X may be any deep stretch of ≥ 46 nodes (no
start/rest cut and no "0 start"): U = two letters with u on place 4, Y offers o(X) − 4; if X starts i d, u on place 3
and Y offers o(X) − 3.

## 5. 43.10 carried over: no constant changes

43.10 uses the pieces and junction nodes only, **no small block**, so no d/g condition. The mixing condition keeps only
"the two colours never differ by more than e in an initial part" (nothing is excluded). What changes:

| count | lobster | deep |
|---|---|---|
| a cut moves to a letter boundary by at most | 2 | 3.5 |
| nodes of each colour on a piece | > (n − 4)/3 | ≥ (4n − 2)/9, still > 30 |

With Err = the most nodes a boundary moves = 3.5·(pieces) + (junctions), the end places need μ ≥ 4 Err + 2E + 20
(printed: 8K + 2E + 20). The printed conditions still give it:

| theorem | pieces, junctions at most | 4 Err + 2E + 20 at most | μ from the printed condition |
|---|---|---|---|
| first, second | 3·2^H − 1, 2^H − 1 | 2^H (12e + 48) + 2 | 2^H (16e + 60) |
| third (three pieces) | 4·2^H − 1, 2^H − 1 | 2^H (16e + 62) + 20 | 2^H (20e + 75) |
| top node | 7.5·2^H − 3, 3·2^H − 2 | 2^H (24e + 123) − 30 | 2^H (32e + 120) |

The exact counts matter: with 7.5·2^H and 3·2^H the top-node row fails at e = 1, H = 1 (314 against 304).

E (sum of the blocks' colour differences): pieces ≤ 2e each, junctions 1; for the top node the sharper count
(uncut stretch ≤ e, a stretch in two pieces ≤ 3e together, so E ≤ 12e·2^H + 3·2^H) is needed. The block counts here are
finer than the printed K, which would not be enough with 3.5 at large H. **Not checked:** the lopsided junctions of 43.10.

## 6. Mixing the two kinds

Yes, per stretch, at no cost: a junction sees a piece only through the places of its two ends, and both statements offer
the same ones. The colour condition of 43.10 is asked of every stretch. **Not tried:** one stretch that is partly
lobster and partly deep.

## 7. Checks (`sh src/cubic3/bricks11/run.sh`; a few minutes, 4 threads)

Whole trees built by §§3 and 4 and tested from the definition of α-labelling. Skeleton and induction of `check8.cpp` are
reader B's check of 43.8; the deep pieces come from the ENDS11 writer's assembler (a plain search when it gives up, once
in these runs), the lobster pieces from an earlier reader's search.

| run | trees | result |
|---|---|---|
| 43.8, four runs, up to 12 junctions, to 15,296 nodes | 740 | all right (a few skipped: i/j first and no colour room, or too large) |
| 43.8 with m = 1 at u on place 0 (rule G's form) | 300 | all right |
| 43.9 cases I0, II1, II2, I1 and rule H (3 and 4) | 3,000 | all right |
| control: a on place δ instead of δ + β (43.8) | 100 | all 100 wrong |
| control: two places exchanged | 100 | all 100 wrong |
| control: one place off (43.9) | 300 | 223 wrong; the control leaves half of the cases with U first in the middle unchanged, and those 77 pass |

**Limits.** 43.9's rules G and H were not built over composite arms (G and H are tested as one join; 43.8's trees are
the composite case). 43.10 is counts only: no whole tree was built. No complete search.

## 8. A lead (untested)

m = 0 also works for lobster stretches, and would lower 43.8's "plus 22" to about 12 (m = 0 if σ1 ≥ β0 + 6, else the
m = 1 rows; then nodes(S) ≥ nodes(B) + 12 suffices for the colour counts).
