# Both spine ends on chosen places for spines of d, g, i, j (reader B, 30 Dec 2026)

**Theorem (computer-assisted).** *Take a path (the spine) carrying at every node one of the branches d, g, i, j, with at
least 22 nodes in all. Ask for the first spine node on place p of its side and the last on place q of its side, both
places existing, where the smaller of p, q is at most 4, the larger is at least 5 if the smaller is 0, and p ≠ q if
the two spine ends are on one side. Then some [α-labelling](../../GLOSSARY.md#alpha-labelling) does it.* The same holds
with p and q both counted from the tops of their sides. No pair is excluded by parity and there are no exceptional trees.

**Verdict: proof complete, my check passes.** Both computer parts have two separate programs: the walk (referee A's
and mine) and the cut and base (the writer's and mine). The status word is for the helm to enter.

This is the statement of the lobster case (README §43.4, Statement D) for a second class of spines: every spine node
carries something 3 steps deep. It is not the statement for all eleven branches of README §43.7.

**Method.** Kotzig's joining rule (1973, Lemma 5; Classical) and the block of
[`lobster_deg3_27dec.md`](lobster_deg3_27dec.md) §3, with blocks taken from both ends of the word and the program
carrying the *set* of pairs of places that can be left for the middle. First written in
[`ENDS11.md`](../../src/cubic3/ENDS11.md); referee A ([`ends11_A.md`](../../tools/meet/referee/ends11_A.md)) found a
gap in its pruning rule and repaired it. No statement placing both spine ends for such trees was found in what we
have read.

![the four branches, and one labelling (picture by the first writer)](../../figures/ends11.png)

![the same labelling on the number line](../../figures/ends11_B.png)

## 0. Words

| word | meaning | example |
|---|---|---|
| [spine](../../GLOSSARY.md#spine), letter, word | the path; what one spine node carries; the letters read along the spine | `dgij` is the tree in the picture, 22 nodes |
| d, g, i, j | the branch: a leg of 3 nodes; a node with arms of 1 and 2 nodes; arms of 2 and 2; a 2-node arm and a node with two leaves | 4, 5, 6, 7 nodes with the spine node |
| [side](../../GLOSSARY.md#side), place, top | the two colour classes; a place is a position 0, 1, 2, … on a side; the top is the last one | |
| α-labelling | places fill both sides, and the n − 1 edge sums (place + place) are 0, …, n − 2. Graceful numbers: the place on one side, n − 1 − place on the other | the picture: spine on 1, 11, 8, 19 |
| D pair | a pair (p, q) as in the theorem | (1, 2), (0, 7), (3, 40); not (0, 3) |
| π | (number of letters − 1) mod 2: whether the two spine ends are on different sides | `dgij`: π = 1 |
| [block](../../GLOSSARY.md#block) | a front piece x and a back piece y labelled together on the lowest places | `d` and `j` |
| cut | label a beginning x alone and the rest y on the next places up, then join | |
| walk, state | the list of which end places can be left for the middle, letter pair by letter pair | |

## 1. Reduction (by hand)

Reading the word backwards swaps p and q and keeps π. So take p ≤ q; then p ≤ 4, and q ≥ 5 if p = 0. Replacing every
place by (size of its side) − 1 − place turns each edge sum s into n − 2 − s, so an α-labelling stays one: this gives
the statement counted from the tops.

A word with 22 or more nodes has at least 10 nodes on each side. A letter brings at least 2 nodes to each side, so 5
letters are enough; words of 4 letters were listed by machine (spine nodes alternate sides, and a letter brings (own
side, other side) = d (2,2), g (3,2), i (3,3), j (3,4)). So places 0 to 9 exist.

Induction on the number of nodes n. Cases: q ≤ 9 except (4, 8) with π = 0 (walk, §3); q ≥ 10, and (4, 8) with π = 0
(cut and base, §4).

## 2. Two tools (by hand)

**Block.** Let w = x M y with x, y of L letters, M non-empty. Let x and y together have k nodes, labelled so that the
lowest places of each side are filled, the k − 2 edges inside x and y have the sums 0, …, k − 3, the first node of x
is on P and the last node of y on Q. Let the last spine node of x be a places below the highest used place of its
side, and the first spine node of y b places below that of its side. If M has an α-labelling with its spine ends on
(a − 1, b) or on (a, b − 1), then w has one with ends on (P, Q).
*Proof.* Raise every place of M by the number of nodes of x and y on the same side. The sides are filled and the sums
inside M become k, …, n − 2. Let u places be used on the side of the last node of x, and so k − u on the other, where
M begins. If M begins on P', the joining edge has sum (u − 1 − a) + (k − u + P') = k − 1 − a + P'. At the other end it
is k − 1 − b + Q'. For the two choices of (P', Q') these are k − 2 and k − 1. ∎ (M has the same π as w.)

**Cut** (Kotzig). Let w = x y. Let z be the number of nodes of x on the side of its own last spine node, g their number
on the side of the last spine node of w. If x has an α-labelling with its ends on (p, z − 1 − d) and y one with ends
on (d, q − g), then w has one with ends on (p, q).
*Proof.* Raise the places of y by the number of nodes of x on the same side. The sums of y become |x|, …, n − 2, and
the joining edge has sum (z − 1 − d) + (|x| − z + d) = |x| − 1. ∎

## 3. The walk (q ≤ 9)

Write the word as u₁ … u_k [c] v_k … v₁; the centre letter c is there when π = 0. Put K₀ = {(p, q)} and let K_t be a
set of pairs (a, b) each reached from a pair of K_{t−L}, L ∈ {1, 2, 3}, by the block with front u_{t−L+1} … u_t and
back v_t … v_{t−L+1} that the program has actually found and tested. By the block tool, if the middle after t letter
pairs has a labelling with ends in K_t, then w has one with ends (p, q). A word is **accepted** if for one of
j = 0, 1, 2 some (a, b) ∈ K_{k−j} is met by a direct labelling of the middle u_{k−j+1} … u_k [c] v_k … v_{k−j+1}. Every
block and every middle is a found labelling tested from the definition, so an accepted word has its labelling.

What is left is a statement about **all** words. The state after t letter pairs is (K_{t−2}, K_{t−1}, K_t, the last
two letter pairs, the number of nodes, capped). The next state is a function of the state and the next letter pair,
**and it is monotone**: larger sets give larger sets. Acceptance is monotone too. There are two ways to close it.

### 3.1 Referee A's way, and why the pruning rule is right

Referee A's program keeps a list of stored states. A new state is **dropped** if a *coverer* has the same last two
letter pairs, contained sets and at least as many nodes; every stored state is expanded by all 16 letter pairs.
Coverers are stored states that are accepted and have 4 or more letter pairs. A run counts only if it ends with the
list exhausted (CLOSED), every unaccepted stored word labelled directly (refused 0), and no coverer having an
unaccepted state among its stored descendants (bad-coverers 0).

*Proof that such a run labels every word.* Call a stored state *clean* if it and all its stored descendants are
accepted. In the final run every coverer is clean. **Claim H(m): for every clean state s and every sequence e of m
letter pairs, the state s·e is accepted.** m = 0 is the definition. For e = l e′: if s·l was stored, it is clean, so
use H(m − 1). If s·l was dropped, some coverer v, which is clean, has the same last two letter pairs, sets contained
in those of s·l, and at least as many nodes. By H(m − 1), v·e′ is accepted. Monotonicity keeps the sets of v·e′
inside those of s·l·e′, the last two letter pairs agree, so the same middle words are asked, and v·e′ has at least as
many nodes, so it is asked for every centre letter that s·l·e′ is asked for. Hence s·l·e′ is accepted. ∎ Now every
word: follow its letter pairs down from the empty state along stored states. Either all are stored, and the word is
accepted or was labelled directly; or some step is dropped, and then H applied to the coverer finishes it, as above. ∎

**The ban loop needs no argument of its own.** Banning and rerunning is only a way of finding a run with bad-coverers
0; only the last run is the certificate, and the proof above reads nothing from earlier runs. What the proof does use:
monotonicity, which needs THR = 64 (all three block lengths always tried, since a set holds at most 55 pairs here),
and that each block or middle gives the same answer whenever asked (the searches use fixed seeds and the answers are
memoised).

### 3.2 A second certificate, with no bans (my program, [`walk2.cpp`](check_ends11/walk2.cpp))

Here the state keeps one more set, K_{t−3}, and a word may be finished with j = 0 to 3 (middles of up to 7 letters).
Any smaller set may be used in place of a set the walk has found, since the block tool only needs each pair in it to be
real; so K_{t−3} is emptied when a state was accepted without it.

1. The sequences of fewer than K₀ = 4 letter pairs are expanded one by one. Each is accepted, or else each of its words
   with 22 or more nodes is labelled directly.
2. The states after exactly 4 letter pairs, and their successors, are offered to a set V. A state is left out if a
   member of V has the same last two letter pairs, contained sets (the same third letter pair back when its K_{t−3} is
   not empty) and at least as many nodes. Otherwise, if it is accepted it joins V and all 16 successors are offered.
   A state that is not accepted is allowed only if it does **not** come from a member of V: its words are labelled one by
   one, its successors are offered under the same rule, and it never covers anything.

A run is CLOSED when nothing is left to offer, no successor of a member of V was refused, and no word labelled one by
one was missed. *Proof that this labels every word.* Every member of V is accepted and each of its successors is
accepted or covered by a member of V; so by monotonicity, and induction on the length of the extension, every
extension of anything covered by a member is accepted. Every other word lies on a chain of states followed one by one
(accepted or labelled directly) until, possibly, a covered one. ∎ Nothing depends on the order of the search, there is
no ban list, and a run either is a certificate or says OPEN. It shares no code with the writer or referee A: its own
tree builder, labelling search (bit masks; largest or smallest free sum first), blocks, state and closure. The middle
may be left on places 0 to 6 (π = 0) or 0 to 7 (π = 1).

## 4. The cut and the base (q ≥ 10, and (4, 8) with π = 0)

**Cut.** For every p ≤ 4, every q from 10 to 60, both π and every beginning, some beginning x of at most 4 letters has
a labelling with first spine node on p and last spine node d places below its top such that (d, q − g) is a D pair.
For q > 60 the conditions no longer change: q − g is then over 9, so they ask d ≤ 4, q − g ≥ 5 and d ≠ q − g. Such an
x has at most 22 nodes, so for n ≥ 44 the rest y has at least 22 nodes and is labelled by induction.

**Base.** Every word with 22 to 43 nodes (59,380 words) and every such pair has a whole labelling, tested from the
definition.

## 5. The check

Run on 4 cores, 15 GB; at most 4 threads at a time.

| what | command (in a work directory) | result | time |
|---|---|---|---|
| referee A's walk, π = 0, 30 pairs | `walkfix.cpp`, R = 5, THR = 64 | 30 CLOSED, refused 0, bad-coverers 0 | 2,540 s on 2 threads |
| the same, π = 1, 34 pairs | `multi.cpp`, R = 6 | 33 CLOSED; (1,9) **stopped** at the program's 1,500 s cap | 4,587 s on 2 threads |
| the same, (1,9) | `walkfix.cpp`, R = 6, no cap | CLOSED, refused 0, bad-coverers 0, 87 rounds | about 50 min on 2 threads |
| the same, (0,9) | `multi.cpp` with the longer cap, R = 7 | CLOSED, refused 0, bad-coverers 0, 68 rounds | 4,027 s on 2 threads |
| my walk, 30 pairs π = 0 | `walk2 0 6 4 p q …` | 30 CLOSED, 0 words missed | 1,578 s on 2 threads |
| my walk, 35 pairs π = 1 | `walk2 1 7 4 p q …` | 35 CLOSED, 0 words missed | 3,403 s on 2 threads |
| the writer's cut | `run.sh` (`cut`, `cut48`) | 0 open; 10,588 + 32 beginnings | seconds |
| my cut | `cut2 cut 60` | 0 open; 10,620 beginnings, longest piece 22 nodes | under 1 s |
| the writer's base, 22 to 43 nodes | `assemble dgij all 22 43 32 {0..31}`, `all48` (as `run.sh`) | 0 missed; 2,930,720 + 26,126 = 2,956,846 labellings | about 2 h, 1 to 2 threads |
| the writer's random words | `assemble dgij 1000 6 150 {1..7}` | 7,000 right, 0 wrong, to 856 nodes | 2 min |
| my base | `cut2 base 22 43 16 {0..15}` | 59,380 words, 2,956,846 labellings, 0 missed | 4,896 s on 2 threads |

`run.sh`'s loop over the parts was stopped by a careless `pkill` of mine after part 13; parts 14 to 31, `all48` and
the random words were then run by hand with the same commands. An early run of my base reported one miss (`djjjd`,
places 2 and 12): my program had remembered a failed quick search and reused it for the thorough one. A labelling is
found on the second try; I mended the memory and ran the base again from the start. The numbers above are from that run.
All my programs rerun with `sh check_ends11/run.sh` (the script itself has not been run end to end); its base output is in [`cert_base.txt`](check_ends11/cert_base.txt).

**(0, 9) certificate.** Mine (same program and settings as `check.sh`): `bad-coverers 0 rounds 68 … pair (0,9): CLOSED; followed 461411
stored 461411 refused 0, direct 146702`. In `cert64.txt`: rounds 71, followed 424973, direct 155057. What must agree
(CLOSED, refused 0, bad-coverers 0) does; the counts differ with thread order.

**How `check.sh` was split.** It was not run as one script. Its three parts were run as separate jobs of 2 threads each
(programs identical except `4` threads → `2`): the π = 1 batch, then the π = 0 loop after it, and (0,9) alongside. All
65 lines are in [`cert_checksh_readerB.txt`](check_ends11/cert_checksh_readerB.txt); mine are in
[`cert_walk2.txt`](check_ends11/cert_walk2.txt). One defect to mend in `check.sh`: the 1,500 s cap per pair in
`multi.cpp` makes a slow machine report 64 of 65; nothing was refused, the run of (1,9) was only cut short.

**Whole labellings** (item 5; [`dump.cpp`](check_ends11/dump.cpp) prints what the writer's construction builds,
[`check.py`](check_ends11/check.py) rebuilds each tree on its own and tests the definition): 1,500 random words of 6 to
60 letters (to 349 nodes) and 100 of 100 to 150 letters (to 835 nodes), all right. Controls that must fail, on each:
two places exchanged (twin leaves excepted), near end off by one, far end off by one, one letter changed: none
accepted. A control for `walk2`: the pair (3, 3) with π = 0 asks two nodes of one side for one place; it ends OPEN, all 17,402 short words missed.

## 6. By hand and by machine

**By hand:** the reduction (§1), the two tools (§2), why blocks plus acceptance label a word, both closing arguments
(§3.1, §3.2), why q > 60 adds nothing (§4).

**Machine only:** the walk's finite closure (two programs, §5); the cut's table of beginnings and the base (two
programs); the side sizes of 4-letter words. No written argument was found to replace the cut's table: it needs a
labelling for each short beginning, which is itself a list of examples.

**Not done:** not in Lean; no new literature search; referee A's `own.cpp` was not rerun.

## 7. A lead (mine)

The ban loop can be dropped. Three changes did it: finish a word from up to three letter pairs back instead of two;
start the closed set at 4 letter pairs; and let a state that is refused at the start be followed word by word without
ever covering. With these every pair closes in one pass, on 8,800 to 87,856 kept states, against 75,000 to 460,000
followed per round (up to 87 rounds) in the repaired walk. Two observations from getting there: before the other changes, at R = 6 most π = 1
pairs stayed open, so the number of places left to the middle matters more than the depth; and the states refused without
the fourth set were mostly d's (`dddddd|dddddd`), where the set two pairs back is empty. **Untried:**
the same program for five or eleven letters, where the writer's walk ran out of room.
