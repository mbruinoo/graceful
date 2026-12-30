# The forked-tree theorems with deep stretches (reader B, one file, 30 Dec 2026)

**Result.** The theorems of README §43.8, §43.9 and §43.10 (first, second, third theorem and the top node) hold when
stretches are made of the four deep branches d, g, i, j, alone or mixed with lobster stretches, one kind per stretch.
§43.10 keeps every constant. §43.8 and §43.9 need one condition on the first letter of a deep stretch next to a junction
(or a colour count): **a bare node put in front of i or of j has no α-labelling.**

**Reader B's check: passed** (details in §6). Computer-assisted through Statement D, ENDS11 and the small blocks of §2.
**Status: Proved** (README 43.12). First writer: [`BRICKS11.md`](../../src/cubic3/BRICKS11.md); referee A:
[`bricks11_A.md`](../../tools/meet/referee/bricks11_A.md) (stands with small repairs; all four are made here). Not
covered: the lopsided junctions of §43.10 and the "ends need no heavy stretch" addendum of §43.8.

![the stacking with no small block, and the two small facts](../../figures/bricks11_B.png)

## 0. Words

| handle | plain meaning | small example |
|---|---|---|
| [spine](../../GLOSSARY.md#spine), letter | a path; what one spine node carries | |
| lobster letter 0, 1, 2, 3 | nothing; a leaf; a leg of 2 nodes; a node with two leaves (1, 2, 3, 4 nodes with the spine node) | 3 1 0: 7 nodes |
| deep letter d, g, i, j | a leg of 3 nodes; a node with arms of 1 and 2; arms of 2 and 2; a 2-node arm and a node with two leaves (4, 5, 6, 7 nodes) | d g: 9 nodes |
| stretch; lobster or deep | a run of spine between junctions or ends, written as a word; all its letters are of one kind | g d j i |
| mixed (lobster stretch) | no three 0s in a row; no 8 letters in a row all 1 or 3, or 0 and 2 in turn | 2 1 1 2 1 1 |
| junction u | a bare node joining three stretches | |
| [side](../../GLOSSARY.md#side), place, depth | colour the nodes in two colours so that every edge joins two colours; places 0, 1, 2, … on each; depth = (size of the side) − 1 − place | side of 5: place 1 is depth 3 |
| own, other | the nodes a letter has of its spine node's colour, and of the other | d (2,2), g (3,2), i (3,3), j (3,4) |
| r(Z), o(Z) | nodes of the arm Z of the colour of its node next to u, and of the other colour (u's colour) | one letter g: r = 3, o = 2 |
| small block U | u together with the first m letters of a stretch, labelled alone | u + d is a path of 5 nodes |
| pair (p, q) / D pair | places asked for the first and last spine node, counted from the same end of their sides; smaller at most 4, larger at least 5 if the smaller is 0, different if on one side | (1, 2), (0, 7); not (0, 3) |

## 1. Inputs

1. **Statement D** (README §43.4, Proved): a lobster stretch, mixed, of at least 67 nodes, has an α-labelling with its
   spine ends on any D pair.
2. **ENDS11** ([`ends11_B_30dec.md`](ends11_B_30dec.md), Proved): a deep stretch of at least 22 nodes has one for any D
   pair. No exclusions, no exceptional trees.
3. **Small blocks** (§2).
4. **Stacking** (Kotzig 1973, Lemma 5; proved in [`long_arms_B_29dec.md`](long_arms_B_29dec.md) §2). Cut a tree into
   blocks, each with its own α-labelling, and give them consecutive places, the first lowest. It is an α-labelling if the
   joining edges satisfy: between **neighbouring** blocks, place of the upper end = depth of the lower end; **skipping one
   block M**, place of the upper end = depth of the lower end + (nodes of M of the lower end's colour).
   Turning every place x into (side size − 1 − x) keeps it an α-labelling and swaps place and depth.

## 2. The small blocks (machine; exhaustive; [`small.py`](check_bricks11_B/small.py))

u + letters means the word "0" followed by the letters. x is its last spine node.

| U | what exists |
|---|---|
| u + d, u + g | u on place 2 (its top) with x at depth 0; u on place 0 with x at depth 1 (d), 2 (g); never u on place 1 |
| u + i, u + j | **no α-labelling at all** (u + i is three legs of 2 nodes) |
| u + two deep letters | u on place 3 exists for all 16 pairs; u on place 4 for all but i d |

Least depth of x found, u on place 3: dd 2, dg 1, di 0, dj 0, gd 2, gg 1, gi 0, gj 1, id 0, ig 0, ii 1, ij 0, jd 0, jg 0,
ji 0, jj 0. On place 4: dd 4, dg 0, di 2, dj 2, gd 1, gg 0, gi 0, gj 0, id none, and 0 for the other seven.
The lobster small blocks are the 20 rows of [`long_arms_4_B_29dec.md`](long_arms_4_B_29dec.md) §5, unchanged.

**Side bounds.** Every deep letter has at least 2/5 of its nodes on each colour (2 of 4, 2 of 5, 3 of 6, 3 of 7), so a
deep stretch of n nodes has at least 2n/5 on each side. A lobster stretch has at least (n − 4)/3.

## 3. §43.8 with deep stretches

**Theorem.** T as in §43.8 (at most 3 edges per node, a branching spine, at least one junction). Each stretch is a
lobster stretch (mixed, at least 75 nodes) or a deep stretch (at least 29 nodes; in a tree with both kinds ask at least
75 nodes of every stretch). Each junction u has a chosen stretch s(u) and an outweighed branch B(u) on another side,
with nodes(s) ≥ Σ (nodes(B(u)) + 22) over the junctions that chose s. **And**, for each junction u whose s(u) is deep,
either

* (a) the letter of s(u) next to u is d or g; or
* (b) s(u) is chosen by u only, and has at least 6 more nodes of the colour of its node next to u than B(u) has of u's
  colour.

Then T has an α-labelling.

**Proof.** The proof of [`long_arms_4_B_29dec.md`](long_arms_4_B_29dec.md) §§3–4, with these changes. Root (§4.1), the
induction statements (P) and (Q), and the orders of the blocks are word for word; they use of a child branch only that
its node next to u can be asked at any depth 0 to 4, which D and ENDS11 both give.

*The cut* of a stretch chosen at both ends: the upper piece is the shortest beginning with at least nodes(B(u)) + 22
nodes. A letter has at most 7 nodes, so the upper piece has at most nodes(B(u)) + 28 and the lower at least
nodes(B(v)) + 16. (Lobster: + 25 and + 19, as before.) Both pieces are long enough for their theorem.

*The small block, deep S.* S is the chosen stretch read from u (or a piece of it), B = B(u). Colour u with 0; b (the
node of B next to u) and the first node of S have colour 1. Let β1, β0 be the numbers of nodes of B of colours 1 and 0,
and σ0, σ1 those of S. In every case nodes(S) ≥ nodes(B) + 13.

| case | U | u on place d | u at depth p | x at depth δ | a (next spine node of S) goes on | why a is at depth ≥ 5 in the rest A |
|---|---|---|---|---|---|---|
| m = 0: σ1 ≥ β0 + 6 | u alone (x = u) | 0 | 0 | 0 | place β0 | A = S has σ1 nodes of a's colour |
| m = 1: σ1 ≤ β0 + 5 | u + first letter (d or g) | 2 | 0 | 0 | place β1 | A has σ0 − 2 nodes of a's colour, and σ0 ≥ nodes(B) + 13 − β0 − 5 = β1 + 8 |

If σ1 ≤ β0 + 5 then (b) fails, so (a) holds and the first letter is d or g. The stacking conditions are those of §4.3:
u at depth p and b on place p (p = 0, asked of B), x at depth δ and a on place δ + β, where β counts the nodes of B of
x's colour. The rest A is a deep word of at least nodes(B) + 13 − 5 ≥ 22 nodes (B contains a whole stretch, so it has at
least 29), and both pairs asked of A (a's place, with the far end at depth d_A ≤ 4) are D pairs counted from the top.
In (Q) the value d is 0 or 2, at most 4, as needed. In (P) the block R below U is asked for its near end at depth d and
its far end on a place at most 4: a D pair. ∎

*Lobster S* uses the old table with m = 1 or 2 and needs nodes(S) ≥ nodes(B) + 18, which the cut still gives. A junction
sees a child branch only through the depth of its root, so stretches of the two kinds mix.

## 4. §43.9 with deep stretches

Three arms at one node u, each a stretch read from u.

**Theorem.** Let X be a deep arm with at least 36 nodes; Y a deep arm (at least 22) or a lobster arm (mixed, at least 67);
G a deep arm (at least 22), a lobster arm (mixed, at least 67), or any rooted tree that offers depths 0, 2 and 3. If X's
letter next to u is d or g, the tree has an α-labelling. If it is i or j, it has one when **o(X) ≤ r(Y) + 2 or
r(X) ≥ o(Y) + 1**.

**Proof.** Blocks listed lowest first; X′ is X without the letters in U. Each arm is asked for its node next to u on the
place in the table, and for its far end on a place at most 4 from the same rim (chosen different, and at least 5 if the
other is 0), so every pair asked is a D pair.

| case | when | blocks | what is asked | the joining edges |
|---|---|---|---|---|
| I0 | r(X) ≥ o(Y) + 1 | G, u, Y, X | G root depth 0; Y root place 0; X root place o(Y) | u–X skips Y: o(Y) nodes of u's colour |
| II2 | o(X) ≤ r(Y) + 2 | G, U = u + two letters of X, X′, Y | G root depth 3; u on place 3; X′ root place δ; Y root place o(X) − 3 | u–Y skips X′ |
| I1 | first letter d or g, o(X) ≥ r(Y) + 3 | G, U = u + one letter of X, Y, X′ | G root depth 2; u on place 2, δ = 0; Y root place 0; X′ root place r(Y) | x–X′ skips Y: r(Y) nodes of x's colour |

II2: let t be the nodes of u's colour in the two letters. U has t + 1 of them, u is on place 3, so u is at depth t − 3,
and Y's root must go on (t − 3) + o(X′) = o(X) − 3. The place exists on Y's side since o(X) − 3 ≤ r(Y) − 1. δ ≤ 2 by §2,
and X′ has at least 36 − 14 = 22 nodes. I1: u is at depth 0, and X′ has o(X) − 2 nodes of the colour of its first node,
so place r(Y) exists. I0: place o(Y) exists on X's first side. ∎ For d and g, II2 and I1 cover everything.

So with three deep arms **of at least 36 nodes each** the only trees left open are those where all three arms start with
i or j at u and every ordered pair (X, Y) of them has r(X) ≤ o(Y) and o(X) ≥ r(Y) + 3.

**A lobster long arm with deep others.** If X is a lobster long arm and Y, G are deep arms of at least 22 nodes, rule F of
[`long_arms_B_29dec.md`](long_arms_B_29dec.md) §5.5 applies as printed: it asks of Y every place (order II) or depth 0 or
1 (order I), and of G depths 0, 1, 4, which ENDS11 gives.

**Arms on arms** (in the sense of the class of `long_arms_B` §1; "offers e" = some α-labelling has the root at depth e).

* **S.** A deep stretch of at least 22 nodes, rooted at an end, offers every depth.
* **G.** u joined to the roots of T and B and to the first node of a deep stretch Z with nodes(Z) ≥ max(44, nodes(B) + 18),
  where Z begins (at u) with d or g, or σ1 ≥ β0 + 6; T offers 0, and B offers 0 and 2. The new root is the last spine node
  of Z, and it offers 0 to 4. *Proof:* blocks T, U, B, A. If σ1 ≥ β0 + 6: U = u, d = p = δ = 0, a on place β0. Otherwise
  U = u + first letter with u on place 0, x at depth δ = 1 (d) or 2 (g), so p = 2, and a on place δ + β1; here
  σ0 ≥ β1 + 13 and A has σ0 − 2 nodes of a's colour, so a is at depth at least 5. A has at least 39 nodes. ∎
* **H.** A stretch R (deep, at least 22 nodes, or lobster, mixed in the sense of `long_arms_B` §0, at least 32), rooted at its far end, with u at its near
  end; u also joined to a deep arm X with at least 46 nodes and to the root of Y. Y must offer depth or place
  t = o(X) − 4, with 0 ≤ t ≤ r(Y) − 1. If X begins i d: t = o(X) − 3. The root offers 0 to (nodes of R of its colour) − 6.
  *Proof:* blocks R, U = u + two letters, X′, Y; u on place 4 (i d: place 3), so R's near end is at depth 4 (3), X′'s root
  on place δ ≤ 4, Y's root on place (depth of u) + o(X′) = t. ∎

## 5. §43.10 with deep stretches: every constant stays

**Theorem.** The first, second and third theorems of §43.10 and the top node hold as printed when each stretch is a lobster
stretch satisfying condition 3 (5 in the proof files) or a deep stretch in which the two colours differ by at most e in
every initial part.

**Proof.** The rough labellings ([`long_arms_8_B_29dec.md`](long_arms_8_B_29dec.md) §2 and §7,
[`long_arms_12_B_29dec.md`](long_arms_12_B_29dec.md) §§2–3, [`top_junction_B_29dec.md`](top_junction_B_29dec.md) §2) speak
of lengths only, so nothing changes. No small block is used, so there is no d or g condition. In the passage to nodes:

* A cut moves to the nearest letter boundary, at most 3.5 nodes (lobster: 2). A parent stretch is never cut, so it has no
  rounding. A junction is one node of rough length 0.
* Let Err bound, for every boundary, the difference between the real number of nodes below it and the rough one, and let E
  be the sum of the colour differences of all blocks. The count of §3 of `long_arms_8_B`, with Err in place of 2K, gives
  every free end a place q ≥ 8 and depth at least 7 as soon as **μ ≥ 4 Err + 2E + 20**.
* Three pieces: the middle piece may be off by 7, but it is never below a boundary without the other two, so the error is
  still at most 3.5 for each block below.
* Every piece has at least μ − 7 ≥ 100 nodes: more than 40 on each side if deep, and if lobster at least 25 letters, so D
  applies. A deep piece is covered by ENDS11. A block's colour difference is at most 2e (a junction: 1).

**Exact counts.** A junction branch of height h needs its single end stretches cut only on the first-branch side; this
matters for the top node only.

| theorem | cut pieces of end stretches, at most | parent stretches | junctions | Err ≤ | E ≤ | 4 Err + 2E + 20 ≤ | μ from the printed condition is at least |
|---|---|---|---|---|---|---|---|
| first, second | 2·2^H | 2^H | 2^H | 8·2^H | 2^H (6e + 1) | 2^H (12e + 34) + 20 | 2^H (16e + 60) |
| third | 3·2^H | 2^H | 2^H | 11.5·2^H | 2^H (8e + 1) | 2^H (16e + 48) + 20 | 2^H (20e + 75) |
| top node | 4.5·2^H | 3·2^H | 3·2^H | 18.75·2^H | 2^H (15e + 3) | 2^H (30e + 81) + 20 | 2^H (32e + 120) |

Each row holds for all H ≥ 1 and e ≥ 1. (Top node: a branch of height h has b(h) = 3.5·2^h − 2 blocks as in
`top_junction_B` §3, of which at most 1.5·2^h are pieces of end stretches.) **No larger constant is needed.** ∎

## 6. Reader B's check

`sh notes/proofs/check_bricks11_B/run.sh` (under 10 minutes, 4 threads). Written from the proof pages and from this
file; the writer's and referee A's programs were not opened. The piece labeller
([`lab.cpp`](check_bricks11_B/lab.cpp)) is new (local search on short words; the Cut and Block tools on long ones); it only
proposes. Every whole tree is tested from the definition of an α-labelling ([`common.py`](check_bricks11_B/common.py)).

| what (run) | trees | nodes | result |
|---|---|---|---|
| small blocks, exhaustive (`run.sh`) | all | 5 to 15 | as in §2 |
| §43.8, deep stretches, heights 1 to 5, both m where allowed (full size: `check89.py 1`) | 222 | 112 to 1,843 | all right; up to 9 junctions, 44 trees with a cut stretch |
| §43.8, deep and lobster stretches mixed | 60 | 249 to 927 | all right |
| §43.9 and arms on arms: cases I0, II2, I1, rule F, rule G (also G on G), rule H (u on 4 and on 3), 80 each | 480 | 82 to 684 | all right |
| §43.10, `run.sh`: first, second, third theorem and top node, 2 and 3 levels, **31 of the trees mixing deep and lobster stretches** | 35 | 27,266 to 216,743 | all right |
| §43.10, `check10.py big`: two trees of three junction levels, and more of the second and third theorems | 10 | 77,877 to 415,081 | all right |
| control: two places exchanged (§43.8; §43.10) | 20; 3 | | all wrong |
| control: a on place δ instead of δ + β (§43.8) | 20 | | all wrong |
| control: one place off by one (§43.9; §43.10) | 48; 3 | | all wrong |
| control: colour counts ignored in the joining edges (§43.10) | 3 | | all wrong |

In every right §43.10 tree the program also asserts: each boundary has one edge, centred; free points at least μ inside;
each free end at place q ≥ 8 and depth ≥ 7; each piece's two places are a D pair; 4 Err + 2E + 20 ≤ μ; the colour bound e.

**While building.** One earlier run of my builder asked rule G's one-letter block without the room for it (my bug, not the
rule's: the proof takes it only when u alone fails); fixed. At end stretches only 2.5 times a parent stretch, one top-node
tree of three levels had no root place; with longer ends (3.2 times, still far below the theorem's) all are found.

**Limits.** The whole trees for §43.10 are far smaller than the theorem asks: conditions 1, 2 and 4 are relaxed (parent
stretches of a few hundred to a few thousand nodes), and in the third theorem a junction of kind F has D a few W, not 50 W.
Kept: μ ≥ 4 Err + 2E + 20 computed from each shape's counts, condition 3's ratios (second theorem as printed), and the
colour bound e. In §43.9, rules G and H are built as single joins and one level of G on G; §43.8's trees are the composite
case. ENDS11, Statement D and the lobster table were not rerun. No search for a counterexample to the open cases.

## 7. Differences from the first writer's page

* "m = 0 is guaranteed by sizes only if …" is not claimed (referee's point 1); nothing here says the conditions are needed.
* "Only trees left open": all three arms at least 36 nodes, and both inequalities for every ordered pair.
* The counts of §5 use that parent stretches are never cut, so the top node needs no sharper colour count.
* Rule G asks B only the depths 0 and 2.

## 8. A lead (mine, not checked)

A parent stretch is never cut, so it carries no rounding error. With that count, condition 4 of the first theorem
(320e + 1200) seems to have room: about 240e + 900 would still give μ ≥ 4 Err + 2E + 20. The other uses of condition 4 have
not been re-read for that.
