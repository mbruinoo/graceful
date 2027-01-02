# One giant pile, v two or more edges away, too few helpers: the small cases and the long bare way (2 January 2027)

Brief: [2027-01-02_one_pile_rest.md](briefs/2027-01-02_one_pile_rest.md). It continues §6 of [zero_one_pile.md](zero_one_pile.md). For v next to p, and for v further away with enough helpers,
the theorem is in [theoremOP_B.md](proofs/theoremOP_B.md) (Proved there; nothing on this page is used in it).

## 0. Result

One node p carries a pile of leaves that is very large compared with the rest of the tree. We ask for a graceful labelling with 0 on a chosen node v at distance L ≥ 2 from p. What was open: fewer helpers in the other branches at p than
top nodes that cannot be closed. **No exception was found, and the length of the way is not the difficulty:**

1. **Observation (short ways).** With the branches of §1 on the way and at v: all 154 + 1078 words for L = 2 and 3 have such a labelling, for N in each of the twelve classes mod 12. All 14 784 cases were written out with real numbers and tested from the
   edges. For L = 4 all 7546 words pass the search with closing tables; 260 of them (every 29th) were also written out. For L = 5: 73 random words by the tables, 35 (every 1499th) written out. None was left over.
2. **Observation (a bare way of every length tried).** If the nodes strictly between p and v have no branches, every list at v in §1 works, for L = 2 to 53 and every class of N, written out and tested. The labellings come in families: one short opening
   is *stretched* by m low and m top nodes (§4), and the numbers that remain to be closed move by multiples of m. So only m mod 12 matters, and the same families serve every L. That last step uses the closing tables, which no referee has read.
3. **Two rules that replace a helper** (§3, by hand): the small number that q₁ gets is paid by a *chain* of kids of low nodes. The chain needs one kid at a low node and nothing at p. With them alone,
   ways of 10, 11, 16, 17 and 30 edges with repeating contents (00l…, P0…, 0S2…, L0l00…) were all done; the bare ones were done up to 7 of 120 cases each, and 2 covers those. On short ways the two rules are not enough (§6).

![One pile, v five edges away](../figures/zero_one_pile_rest.png)

*The smallest kind that was open: no branch at p except the pile, and a bare way. q₁ gets the small number 2 (seen from p), and y, a kid of v, pays for it: it sits 2 below the top number that stays free.*

**Not a theorem for all trees of this kind.** A statement for every word of every length is missing; §5 says exactly what is left.

## 1. Words

| Handle | Plain meaning | Example (picture) |
|---|---|---|
| numbers seen from p | every number minus the number of p, so p is 0 and v is the smallest number | v is −2, y is 10 |
| N | number of edges; always very large, and only N mod 12 counts | 15 |
| way | p = q₀, q₁, …, q_L = v | L = 5 |
| low node, top node | a node on −1, −2, …; a node on a number close to N | q₃, v; q₂, q₄, y |
| pays | an edge of length x pays for the number x; the free numbers are paid by leaves of the pile | v–y has length 12 |
| opening | the numbers of the way, the low and the top nodes, before the middle is filled | all but z |
| head, open | a top node with something below it that has no number yet | y with z |
| content | what is left of the branches at a head after even branches are taken out: nothing, 1 (one leaf or even branch), P (a path of two nodes), 2 (two such paths) | y has content 1 |
| closes | the open nodes at some heads get numbers that pay for each other | z = 5 is half of 10 |
| word | contents of q₁, …, q_{L−1}: 0 nothing, l a leaf, L two leaves, S a star with two leaves, E = l + S, P, 2 | 0000 |
| list at v | the kids of v with content: 1, 11, 111, P, 1P, 11P, PP, 2, 12, 112, each 1 a leaf or a star with two leaves (22 lists) | 1 |
| chain, zone | §3 | y; no zone here |

Why these lists: an opening treats only the content of a head, not the size of its even branches; more of the same kind at v pair off. This reduction is §§3, 4 and 8 of [theoremOP_B.md](proofs/theoremOP_B.md) for heads. For branches at the *low* nodes of the way it was
not written out (§5).

## 2. The run, for L even

Give the low numbers −1, …, −o in order from p to v (v = −o), and the top numbers t₀, t₀+1, …, N−o in order to the kids of 0, −1, …, −o, where a way node comes last among the kids of its low node. Then the lengths are t₀, t₀+1, …, N, each once: inside the kids of −i both number and
length go up by one; from the last kid x of −i the way goes to −(i+1), an edge of length x+i+1, and the next kid is x+1, with length x+1+i+1. The top numbers t₀, …, N−o are paid, the o further lengths are the ones without a number, and only the heads are left.
This is the start of [zero_one_pile.md](zero_one_pile.md); call it **E0**.

## 3. The chain

**The step.** Suppose every length above c is used and c is a top number still without payment. A kid of the low node −i may get the number c − i. Its edge has length c, so c is paid, and now c − i is the number without payment. So the open number goes down by i.
Start with c = t₀, left unpaid on purpose.

* **E1 (L even, chain with at least one step).** Put q₁ on h = c − 1 and q₂ on −1, where c is the open number at the end of the chain. The edges p–q₁ and q₁–q₂ have lengths h and h+1 = c. All is paid.
* **O2 (L odd).** Let A = t₀ − c be the sum of all steps. Put q₁ on A, and let the run start with q₂ on t₀. The edges p–q₁ and q₁–q₂ have lengths A and t₀ − A = c. All is paid. What hangs at q₁ must be numbered near A: a leaf needs A even,
  two leaves A ≥ 3, a star A even and ≥ 4, P needs A ≥ 3 divisible by 3 or 4 (found by listing all small numberings).

In the picture t₀ = 12, the only step is y at v = −2, c = 10, A = 2.

**Lowering a content.** A branch at a way top node can be made harmless: its first node goes to the next low number and its leaves into the chain. So branches of depth at most two leave only heads of content 1. Those close by parity alone: an even head by its half, two odd heads together with an even one.

**Zones.** If the chain is too short, q₂, q₃, … may take the numbers 1, …, m in a fixed order before the way goes down to −1, with edges of lengths 1, …, m among the numbers they pay: orders (2,1), (1,4,2,3) for L even and (1,3,2), (3,1,2), (2,3,5,1,4), (2,5,1,3,4) for L odd.

## 4. Stretching

Take an opening and a way edge e = (−i, c) such that the edges longer than e use exactly the low nodes beyond it and the top numbers above c, and the shorter ones the rest (a *clean cut*). Put 2m bare nodes into e: m new low numbers, m new top numbers. Beyond the cut the low numbers
move by m and the top numbers too; the new nodes zigzag between; below the cut top numbers move by 2m, or by m more for each shorter edge that crosses from the far side. The program finds the moves and tests each result from its edges. Every remaining head moves by a fixed multiple of m.

With L = 6 + 2m and 7 + 2m, m = 0, …, 23, all 22 lists and all N mod 12 are done, except the list P for L = 6 + 2m, where 15 of 288 cases need the opening for L = 8 (then all pass).

## 5. What is left, exactly

1. **Ways with branches, every length.** For L ≥ 5 with a word that is not all 0, only the samples of §0 and the constructor of §3 were run. No counterexample. A rule that reads the way step by step was tried as a finite automaton (§6) and did not become a proof.
   Stretching was started for ways with one node with branches, next to p (words l0…0, L0…0, E0…0, L = 6 to 53): of 38 016 cases 167 are left, 23 of them for a leaf at q₁ and one leaf at v (L = 7 + 2m), and 144 (the word E0…0, list lSS)
   because the run stops after 25 seconds per case. S, P, 2 next to p, and a branch next to v, were not finished. This looks like the next step: stretch at every long bare piece, then treat the ways without long bare pieces.
2. **Richer branches at the way's low nodes.** Two or more contents at one low node were tried only as E and L. At v three are allowed; the reduction to three is an expectation, not an argument.
3. **Linear size.** Everything here is for a fixed rest and a large pile. For a rest of linear size Lemma 1 of [theoremOP_B.md](proofs/theoremOP_B.md) (§§2, 8) has to be applied to each opening. Not done.
4. **Deep branches, the lead of** [zero_one_pile.md](zero_one_pile.md) **§7.** Reader B has gone further with it: §9 of [theoremOP_B.md](proofs/theoremOP_B.md) counts deep branches at top nodes as helpers (one referee). Not taken further here: a deep branch with one helper in it pays only for itself, and deep branches at low nodes are not on this page.
5. **Parity.** A list of leaf heads whose numbers have an odd sum can never close, and four odd heads close only if two pairs have equal sums. For contents 1 parity is the obstacle; E1 and O2 often remove it by changing the numbers of the heads, but not always (00L in §6), and then another opening from the full list does.
   A hand list of the all-even ways was not written.

## 6. What did not work

* **Two open leaf heads of the same parity always close:** Fails; only 56 of the 144 pairs mod 12 do. An early table of mine had it wrong and everything that used it was run again.
* **E0, E1, O2 and the zones alone are not enough.** In a sample (every seventh pair of a word and a list) 10 of 96 cases stay open for L = 2, 189 of 624 for L = 3 and 72 of 3696 for L = 4, for example the word 00L (two leaves at q₃) with one leaf at v and N odd. The full list of openings does all of them.
* **An automaton along the way** (state: open number, step sums and parities of up to a few heads) leaves fewer failures as L grows, but some at every length it was run to, and its list of states did not close. Its limit on the number of sets was also reached, so its counts prove nothing.
  Cause: nearly bare words, where the number of ways to start is small. Stretching handles those; the two have not been joined.

## 7. What was checked

[`run.sh`](../src/glue/one_pile_rest/run.sh) (`long` for the samples): [`openings.cpp`](../src/glue/one_pile_rest/openings.cpp) lists the openings of a small tree; [`words.py`](../src/glue/one_pile_rest/words.py) fills them with the older `closeup` and tests from the edges;
[`stretch.py`](../src/glue/one_pile_rest/stretch.py) is §4; [`build.py`](../src/glue/one_pile_rest/build.py) carries out §3 alone, written apart from `openings.cpp`. The long words of §0, item 3, were put through `build` by a few lines that were not kept.
`run.sh` was run from start to end in this form (5 minutes); the long part was run piece by piece, and its last item was stopped.

* N is 1 200 000 + r with r = 0, …, 11; the L = 2 words also at 2 078 460 + r. That only r matters is the content of the closing tables (identities with denominators dividing 12). "For every large N" rests on them.
* **The closing tables** are in [`tables.json`](../src/glue/one_pile_rest/tables.json) (21 kB), with [`tables.py`](../src/glue/one_pile_rest/tables.py). For each list of heads they hold *rows*: the numbers of the open nodes as fractions of the head numbers and of some free numbers, so that the lengths
  are the numbers. Example: one leaf at a head h, z = h/2. An entry (the heads' remainders mod 12) is in the table if a row gives whole numbers there, or if the list splits into shorter lists that are in it.
  *Check:* `python3 tables.py check` (1 second, no other program): every row is an identity, its numbers fit between 0 and the heads, and the entries are counted again; no faulty row. *Rebuild:* `python3 tables.py make path_to_closeup out.json` (5 seconds).
  The runs above used an older table made by several scripts; for all lists of one, two and three heads, the only ones those runs used, the rebuilt table has exactly the same entries. For four heads the two differ (212 old entries have no row here; more are new).
  *Not checked by it:* that numbers from different groups never coincide for particular heads, and the use of the tables in the search (L = 4, 5) and in the stretching, whose table version is not in the repository. No referee has read the tables.
* All fills end in the same `closeup` program, but every answer is tested by a separate few lines (`far.test`), so a fault there could only lose cases, not invent them.

**Guess against result.** Guess: no exception, and the long bare way is the hard case. Result: no exception; the bare way is the easy one, because it can be stretched, and ways with branches still lack a uniform argument.
