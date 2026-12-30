# Both spine ends on chosen places, beyond lobsters: spines that carry the four deepest twigs

**Not passed by [referee A](../../tools/meet/referee/ends11_A.md) (29 Dec 2026):** the walk of step 1 has a gap in its pruning rule; repaired for the 30 pairs
with π = 0 and for 3 of the 35 with π = 1. No counterexample is known. (The walk has 65 pairs, not 39.)

**Claim (argument with computer steps; gap as above; not Proved).** Take a path (the *spine*) with a
branch at every node, each branch one of **d, g, i, j** below, and at least 22 nodes in all. Ask for the first spine node
on place p of its side and the last on place q of its side, where the smaller of p, q is at most 4, the larger is at
least 5 if the smaller is 0, p ≠ q if the two nodes are on the same side, and both places exist. **Then there is an
α-labelling that does it.** No pair is excluded by parity, and there are no exceptional trees.

![the four branches and one labelling](../../figures/ends11.png)

This is README §43.4 (Statement D) for a second class of spines: trees within 3 steps of a path where every spine node
carries something 3 steps deep. It is **not** the statement for all eleven things a spine node may carry (§43.7): the
brief's full target is open.

**Method.** Kotzig's joining rule (1973, Lemma 5; Classical) and the block of
[`lobster_deg3_27dec.md`](../../notes/proofs/lobster_deg3_27dec.md) §3, as in §43.4. New here: blocks are taken from
both ends of the word at once, and the program carries the *set* of pairs of places that can be left for the middle.

## Words

| word | meaning | example |
|---|---|---|
| [spine](../../GLOSSARY.md#spine) | the path the tree is built along | the thick line in the picture |
| letter | what one spine node carries | **d** a leg of 3 nodes; **g** a fork with arms of 1 and 2 nodes; **i** arms of 2 and 2; **j** a 2-node arm and a node with two leaves |
| word | the letters read along the spine | `dgij` is the tree in the picture, 22 nodes |
| [side](../../GLOSSARY.md#side), place | colour the nodes in two colours, ends of an edge differing; a place is a position 0, 1, 2, … on a side | the white numbers |
| D pair | a pair (p, q) the statement covers | (1, 2), (0, 7), (3, 40); not (0, 3) |
| [block](../../GLOSSARY.md#block) | a front piece x and a back piece y labelled together on the lowest places | `d` and `j` |
| walk | the list, letter pair by letter pair, of which end places can be left for the middle | |
| cut | label a beginning x alone, the rest y alone on the next places up, and join | |
| π | (number of letters − 1) mod 2: whether the last spine node is on the other side from the first | `dgij`: π = 1 |

## The argument

Induction on the number of nodes n. Reverse the word if needed, so that p ≤ q and p ≤ 4. Every word here with n ≥ 22
has at least 10 nodes on each side, so places 0 to 9 exist.

**1. q ≤ 9 (except (4, 8) with π = 0): the walk.** Write the word as u₁ u₂ … u_k [c] v_k … v₁ (the centre letter c is
present when π = 0). A block made of front letters x = u₁…u_L and back letters y = v_L…v₁ (L = 1, 2 or 3) has x's
first spine node on p, y's last on q, x's last spine node a or a+1 below the top of its side and y's first b+1 or b
below the top. By the block rule, if the middle has its two spine ends on places (a, b), the whole word has them on
(p, q). So the block leads from the pair (p, q) to the pair (a, b). Taking blocks one after another, the pairs that can
be asked of what remains form a set; the walk keeps (a, b) from 0 to 5. A word is finished when, for one of the last
three positions, some pair in the set can be met by labelling the few remaining letters (with the centre) directly.

`walk.cpp` follows all sequences of letter pairs. A sequence is dropped when an earlier one with the same last two
letter pairs has sets contained in its sets and at least as many nodes: whatever finishes the earlier one finishes it
(induction on the number of letters still to come). A sequence that cannot yet be finished is kept and extended, is
never used to drop another, and each of its words of 22 or more nodes is labelled directly there and then. The list
of sequences runs out (**CLOSED**) with **refused 0** for all 39 pairs, at about 150,000 to 530,000 sequences each.

**2. q ≥ 10, and (4, 8) with π = 0: the cut.** Take a beginning x of m letters (m ≤ 4; at most 22 nodes), label it with
its first spine node on p and its last d ≤ 9 below the top, and let y be the rest, with end places (d, q − g), where g
is the number of nodes of x on the side of the word's last spine node. Put x on the low places and y above it: the
joining edge gets exactly the missing sum (lobster_deg3 §3, tool 2). `cut.cpp` checks, for every p ≤ 4, q from 10 to 60,
both π and every beginning, that some such x exists with (d, q − g) a D pair: **0 open**. For q > 60 the conditions no
longer depend on q. `cut48.cpp` does the same for (4, 8), which closes with 3 letters. So for n ≥ 44, y has at least 22
nodes and induction labels it.

**3. Base.** For the pairs of step 2 and 22 ≤ n ≤ 43 (59,380 words) every labelling is built (cuts, walk blocks or direct
search) and tested on the whole tree from the definition: **0 missed** (2,956,846 labellings, 26,126 of them for (4, 8)). ∎

Why (4, 8) goes to the cut: one-letter blocks have at most 4 nodes on a side, so they cannot reach place 8, and the
walk for that pair was labelling words one by one without ending.

## Checks

* `assemble.cpp` builds labellings of random words of 6 to 150 letters by the rules above and tests each on the whole
  tree from the definition; it reads nothing from the walk. 9,000+ words to 856 nodes, **0 wrong**. It shares the
  search routine and the block code with the walk, so it is not a second program for the finite checks.
* Not done: a second, independently written walk; a referee.
* Rerun all: `sh src/cubic3/ends11/run.sh` (about 2 hours on 4 cores).

## Coarse pass first

Written before looking: *no refusals beyond parity once words are long.* Random words over all eleven letters, all
pairs: at 16 nodes 59 refusals; from 22 to 31 nodes none that the count mod 2 does not explain; at about 40 and 80
nodes none (about 3% of the 80-node searches ran out of time). So the eleven-letter statement looks true; `coarse.cpp`,
`par.py`.

## Why this route, and where it stops

The induction of lobster_deg3 §§3 to 5 takes one fixed list of blocks and checks which words it misses. Here blocks
from a fixed core set of pairs miss 1 to 2% of beginnings at every depth tried, so the walk carries the whole set of
reachable pairs (as `K.md` does, with the far end as a second coordinate) and needs no separate base.

* **All eleven letters:** not reached. The walk has 121 letter pairs per step; a run expanded 1,122 sequences in 418 s,
  with 136,000 waiting and 28 words refused (by the short blocks, not shown impossible).
* **d, f, g, i, j:** one pair of the 50, (1, 2) with π = 1, closed (2.8 million sequences, 464 s, refused 0). The rest
  were not run (about 6 hours).

## What this means for §43.8 to §43.10

All three use Statement D as their only computer input, so each would hold for stretches made of d, g, i, j (where the
"mixed" conditions, there to avoid excluded pairs, would not be needed) **after** the following letter-by-letter lines
are redone; none of this has been done. §43.8, proof §4.2 cuts a stretch using "a letter has at most 4 nodes": with 7,
the upper piece has at most nodes(B(u)) + 28, and "plus 44" in the theorem becomes about "plus 47". §43.8 §4.3 counts
the colours of the first one or two letters and uses a table of small blocks (its §5) written in lobster letters: the
counts change (a letter has up to 3 nodes on its spine node's side and 4 on the other) and the table must be
recomputed. §43.10 uses the side bound "a stretch of n nodes has at least (n − 4)/3 nodes of each colour"; for d, g,
i, j it is better (about 4n/9), but for all eleven letters only about n/4 (the letter **c** is 3 against 1). Where
§43.8 and §43.10 quote the exclusions (Lemma 1 of lobster_deg3), there are none for d, g, i, j.
