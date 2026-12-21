# Referee clone_B: the clone lemma, the base lines, and the formula list

**Result.** The clone lemma is right, and so is everything that rests on it: the family F and the hooks are finished for all a, b as stated, and one spare fails for every even b ≥ 6. The formula list for F(j; 1, b), j ≤ 2, is complete **for every b**;
the write-up shows this only for a bounded range of b, and the missing part is supplied below. One side remark is false: at stem length 5 the two stars do *not* both peel alone when each has one leaf (12 dots).

Refereed: [`src/f2/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/f2/WRITEUP.md) §1, §2, §4. I read no other report on this file.
My code, in [`work_clone_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_clone_B), was written from the definitions and calls none of the worker's programs; of the worker's files the checks read only the data `bases.txt` and `bases3.txt`.

| # | claim | verdict |
|---|---|---|
| 1a | L − D is graceful, same order of brackets | **NO GAP FOUND** |
| 1b | all of D doubled in place, at once: graceful | **GAP REPAIRED** (two copies can share a gap; their order matters) |
| 1c | every clean set stays clean; the copies are clean | **NO GAP FOUND** |
| 1d | buildable form, k ≤ 2, class A; rests; L′ − D′ = L | **NO GAP FOUND**; k ≤ 2 and class A are both needed |
| 1e | "which pairs are left out" | **GAP REPAIRED** (a second kind is left out as well) |
| 1f | corollary (cones) | **GAP REPAIRED** (one clause about the new spare) |
| 2a | the 28 base lines and the coverage table, all a, b | **NO GAP FOUND** |
| 2b | three stars, one spare, all (a, b, c) ≥ 3; (2, 2, 2) has none | **NO GAP FOUND** |
| 2c | F(1; a, b), a, b ≥ 2; three spares for L = 5, 6 | **NO GAP FOUND** |
| 2d | "from L = 2 on [two stars both peel alone], already with one leaf each" | **FALSE** at L = 5, two spares |
| 4a | turning round, end bound, parity | **NO GAP FOUND** |
| 4b | balance equation | **GAP REPAIRED** (the case "B near c" is not the same list) |
| 4c | the finite list, every b | **GAP REPAIRED** (completeness for large b was not argued); the list itself is right |
| 4d | one spare is not enough, every even b ≥ 6 | **NO GAP FOUND**, given 4c |

## 1. The clone lemma

**Hypotheses it really needs.** L is a graceful line of a tree on at least 3 dots; D is any set of leaves, of any size. Not needed: v, spares, buildability. On 2 dots the two leaves share a bracket and the statement has no meaning.

| part | v on slot 0? | L buildable? | size of D | class |
|---|---|---|---|---|
| (a), (b), (c), L′ − D′ = L | no (D may even contain the end dot) | no | any | – |
| "v is still on slot 0 of L′" | yes, and v not in D | no | any | – |
| (d) L buildable ⇒ L′ buildable | no | yes | 1: all of T, N, B, A. 2: A | see below |
| (d) L − E buildable ⇒ L′ − E buildable | no | only L − E | the same; E any size | see below |
| cones | only to add spares | only for the buildable form | – | A |

**(a)** β outside D gets length |β| − r(β), its rank. Two leaves of D never share a bracket (3 dots or more). Holds.

**(b), repaired.** *Beside p* must mean *immediately* beside p. If p hangs to the left, q to the right, and q is on the slot after p, both copies go into the same gap, and the order has to be p, p′, q′, q. The sentence "besides p there is nothing between p′ and the inside of p's
bracket" is true for that order only. This happens for three or more leaves, not for pairs: in a clean pair the longer bracket passes over the other leaf, and brackets of neighbours facing away from each other do not. Smallest case: brackets 0-4 0-3 2-4 0-1, D = slots 1, 2, 3. With the wrong
order the line was not graceful in any of the 8,536 such cases on up to 10 dots. The rest of step 2 holds: the parent of p is not in D, so every bracket passes over p′ iff over p (p's own over neither), and the free lengths are |p| + r(p) + 1.

**(c)** Holds as written, also when E and D overlap or are equal.

**(d)** L′ − E is graceful by (a) and (c); D′ stays clean on it; and L′ − E − D′ = L − E, also when E and D overlap, since D′ has none of the old dots. One step of class A joins them. (If one leaf of a clean pair also goes in alone, the step is two single inserts, still class A.) Holds.
What fails outside the hypotheses, each the smallest found (n ≤ 11; "near-miss" and "one band" read as in [README §25](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#25-one-band-out-of-place-the-second-move-and-the-decision-tree-in-pixels)):

| what | class | line | D (slots) |
|---|---|---|---|
| three leaves, L′ not buildable | A | 0-6 0-5 0-4 3-6 2-4 1-2 (7 dots) | 1, 3, 5 |
| pair, L′ − E not buildable, E = D | T | 0-4 0-3 2-4 1-2 (5 dots) | 1, 3 |
| pair, L′ not buildable | N | 0-6 0-5 2-6 3-6 1-3 3-4 (7 dots) | 1, 5 |
| pair, L′ − E not buildable, E = D | B | 0-7 0-6 0-5 3-7 1-4 4-6 2-3 (8 dots) | 2, 5 |
| pair, L′ not buildable | B | 0-10 0-9 0-8 2-9 0-6 3-8 1-5 7-10 4-6 0-1 (11 dots) | 2, 7 |

For a single leaf nothing is lost in any of the four classes. So the pair step belongs to class A, and the write-up should say so in the lemma, not only in its setting line.

**1e, repaired.** Rule T4 says nothing about the two leaves' own brackets. So besides the pairs with a block "02", a pair is not clean when every other bracket is right but p's bracket misses q, or q's passes over p. Smallest: 0-4 0-3 2-4 0-1, slots 1 and 2. Taking both out leaves a
graceful line; doubling both gives 0-6 0-5 3-6 4-6 0-1 0-2, with length 2 twice. This kind is the commoner one: 361,510 pairs against 223,492 with "02", n ≤ 12. (The line of F(2; 1, 4) does use "02", as stated.)

**1f, repaired.** The text says a far spare "is under no bracket and changes nothing". Add: *its own bracket is the longest and passes over every old dot except v, so for a clean set E both counts for it are |E|.* This needs v on slot 0 and v not in E. "Leaf of another dot" may be a spare of v; that is harmless.

**Tested** ([`cloneB.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_clone_B/cloneB.cpp)), 0 exceptions to (a), (b), (c), L′ − D′ = L:

* every graceful line on 3 to 12 dots (1,296,234), every clean set of every size (5,280,678), every pair D, E (202,935,654);
* (d), class A, |D| ≤ 2, every line on 3 to 11 dots: 0 lost, lines and rests, with buildability decided by peeling to one edge;
* the worker's count is reproduced: 28,570 lines and 115,535 clean sets of at most 4 leaves for n ≤ 10;
* random lines on 20 to 200 dots ([`big.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_clone_B/big.cpp)): 400 lines, 20,640 clonings, sets of up to 16 leaves, 7,259,040 pairs D, E.

## 2. The family and the hooks

**2a.** [`famB.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_clone_B/famB.cpp) `bases` re-derives every row of `bases.txt`: graceful, v on slot 0, two spares, right tree, right marks; for L ≤ 4 the line and the rests used are buildable. All 28 agree. The three lines with
L = 5, 6 are not buildable, as the write-up says.

*Why this covers all a, b.* A mark s steps by 1, p by 2, c not at all, and every base has a, b ≤ 9. So whether (a, b) is covered depends, from 11 on, only on the parity of a and of b, and a table to 40 decides it. The table gives exactly the exceptions stated: (1, 4) for the star with L = 1, and (a, 1) with
a = 5, 6, 7 and a ≥ 10 for the hook with L = 1. F(2; 1, 4) has 10 graceful lines, 6 buildable; two of them serve both stars with buildable rests and none does so by clean sets, as stated.

*Descendants.* 17,730 lines cloned in random order to a, b ≤ 40, with 0 to 2 extra spares: all graceful, of the right tree, all serving sets still clean, all rests graceful. Buildability of the line and of every rest was decided by peeling for the 356 with L ≤ 4 and at most 19 dots. 0 bad.

*Hypotheses.* v on slot 0 and v's spares are used only in adding spares. "Buildable" means class A. For L = 5 and 6 with two spares only "graceful" is claimed, for the line as well as for the rest; the summary's "the rest need only be graceful" should say that the line itself is not buildable either.

**2b.** All nine three-star lines agree, and all nine are buildable, which the write-up does not claim. The four with 3 or 4 leaves cover all (a, b, c) ≥ 3: each parity class has its own base, with the smallest value of that class in every place. (2, 2, 2): 7 graceful lines, none with every star marked s or p.

**2c.** F(1; 2, 2) has a line ps and F(1; 2, 3) a line sp, both buildable; together they cover all a, b ≥ 2. With three spares, buildable lines found by my own enumeration ([`cover3.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_clone_B/cover3.py)) cover all a, b for
L = 5 and L = 6, from trees on at most 18 dots.

**2d, FALSE.** D(5; 1, 1) with two spares, 12 dots: 85 graceful lines, and in none do both small stars peel alone. That is why the table's own base there is marked cc. True version, checked: with two spares and one leaf each it happens for L = 2, 3, 4, 6, 7, 8; for L = 5 it happens from (1, 2) on, or with three spares.
For longer stems nothing is shown.

**Left open strand.** Reproduced: for H(1; a, 1), a ≤ 8, no graceful line, buildable or not, marks A with s or p and serves both one-leaf dots by clean sets of at most 3 leaves outside A.

## 4. The list of lines, and one spare

**4a.** *Turning round.* The longest bracket joins the ends, so the far end is a neighbour of v; a far spare peels by itself. *End bound.* Slots 0 and N hold c and v, so a leaf of B has length at most max(B, N − B) − 1; c–B is too short as well; the min(B, N − B) − 1 lengths above the maximum and below N come from i + a + 1
brackets. *Parity.* Each slot counts (degree − 1) times, which gives iN + aA + bB even; with a = 1 the statement, and A ≡ i for b even, A ≡ B for b odd. All hold for graceful lines with v on slot 0; buildability is not used.

**4b, repaired.** "For B near c the same with s − β" is not enough: the lists differ. With B = β the ordinary leaves lie on slots β + 1 .. N − 1 and make lengths 1 .. N − 1 − β at most. So the balance reads

* odd brackets: |x − A|, A, β (the bracket c–B), N − s for each spare, β − t for each leaf of B on a slot t < β;
* to be made: s − β for each odd slot s > β, and N − β, …, N − 1.

With B = N − β: |x − A|, the spares, t − B for leaves beyond B, and A if A < B, against B − s for each odd slot s < B, and B + 1, …, N − 1 without A if A > B. The worker's program uses the right lists; only the text is short.

**4c, repaired.** "Finitely many linear systems, hence a finite list for every b" does not follow by itself. A system could leave a slot free besides N, and a family could start to give lines only at large N. The worker's program looks at N < 60 (N < 26 when two unknowns are free), so what is written is a check on a range. To close it:

1. All matchings are solved with N unknown, by a program of my own ([`bal.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_clone_B/bal.cpp), breadth first over partial matchings, whole numbers only): 59, 228 and 1,318 solution spaces for i = 0, 1, 2.
2. In each space the real lines are cut out by linear inequalities (which side of B a slot is on, the sign of x − A, the order of the spares, the range) and by "different slots, whole numbers". Given the balance, nothing else is needed to be graceful.
3. Where two or more unknowns stay free, the inequalities contradict each other: Fourier–Motzkin elimination, exact fractions, no exception ([`solve.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_clone_B/solve.py)).
4. Where only N is free, each slot is αN + γ. The inequalities give one interval of N, the whole numbers a residue class, and "different slots" removes finitely many N. So the valid N are known for all N. ∎

The outcome is the worker's table, every row: 2, 6 and 8 infinite families for i = 0, 1, 2 with the stated classes of b. The rows "three more" of core 2, written out:

| A | x | spares | b |
|---|---|---|---|
| (2N−4)/3 | (N−2)/3 | (N+1)/3, (2N−1)/3 | 2 mod 3 |
| (2N−4)/3 | (N−5)/3 | (N−2)/3, (N+1)/3 | 2 mod 3 |
| (2N−4)/3 | (N+1)/3 | (2N−1)/3, (2N+2)/3 | 2 mod 3 |
| (N−1)/2 | (3N−7)/4 | (3N−3)/4, (3N+1)/4 | 3 mod 4 |
| (N−3)/2 | (3N−5)/4 | (N−1)/2, (N+1)/2 | 1 mod 4 |
| (N−2)/2 | (3N−6)/4 | N/2, (3N−2)/4 | 0 mod 4 |

Isolated lines: none for i = 0; 3 for i = 1 (b = 2, 3); 14 for i = 2 (b = 2 to 5). This is still a computer-assisted case list, now by two programs that share no code. *Hypotheses:* v on slot 0, graceful only, a = 1, b ≥ 2, i ≤ 2.

**Tested.** Brute force of all graceful lines of the cores for b = 2 to 30: 0 differences. For b ≤ 18 the counts are 10, 47 and 69, as stated. Every listed line re-checked from the definition for N < 400.

*The remarks under the table.* For b from 6 to 60 the leaf x gets out, rest graceful, with b even only on the bold line of core 2 (two spares) and never with one spare; with b odd on the bold line of core 1 and on three quarter families: (N−1)/2 of core 0, N/2 − 1 of core 1, (N−3)/2 of core 2. "4 buildable lines and exactly 1 universal"
for b even, and 5 with 2 or 3 for b odd ≥ 7: confirmed for b = 5 to 29.

**4d.** Each of the five cases was re-derived from T4, with the word read from short to long.

| case | why x does not go alone | partner | first letters |
|---|---|---|---|
| 1 | length 2 passes over x | only the leaf on N − 3 | length 3 passes over both: "2" |
| 2, k ≥ 5 | length 2k − 2 misses x | k + 1, or left of x | lengths k, k + 1: "00" |
| 3, k ≥ 5 | the spare's bracket, 2k, misses x | the spare, or left of x | lengths k + 1, k + 2: "00" |
| 4, m ≥ 2 | c–A, 2m + 1, misses x | a leaf of B on a slot ≤ 2m | lengths m + 1, m + 2: "01" |
| 5, k ≥ 3 | length 2k − 1 misses x | k + 1, left of x, or the outer spare | "00", or "0" alone when k = 3 and the partner is on 4 |

The slots named are leaves of B, and the first letters lie strictly between the two leaves' lengths, in every case. The five cases are all the families with b even, and the isolated lines have b ≤ 5, so nothing is missing. *Hypotheses:* v on slot 0, graceful only, b ≥ 6 even. At b = 4 the statement is false (F(1; 1, 4) has a line
that serves both stars), and x also gets out at b = 2, so the bound 6 is right. Brute force for b = 4, 6, …, 24 and the formulas for b ≤ 60 agree.

*With two spares* the bold line for b + 2 is the bold line for b with a clean pair of B's leaves doubled, for every even b from 6 to 58, so by (c) and (d) it serves both stars for every even b ≥ 6.

## Changes I would make to the write-up

1. §1: "immediately beside p"; at least 3 dots; class A in the statement of (d); the second kind of pair in "which pairs are left out"; the clause about the new spare.
2. §2: replace "from L = 2 on they do, already with one leaf each" by the version in 2d. Say that the L = 5, 6 base lines are themselves not buildable.
3. §4: both balance lists; points 3 and 4 above, or a pointer to them; "argued" for the list should read "computer-assisted case list, two programs".

## Running it

```sh
cd tools/meet/referee/work_clone_B; O=$(mktemp -d)
for p in cloneB famB big bal; do g++ -O2 -march=native -o $O/$p $p.cpp; done
$O/cloneB 11 11                       # §1 with buildability, 50 s;  cloneB 12 3: (a)-(c) to 12 dots, 3 min
$O/big 1 300 60; $O/big 2 100 200     # §1, random large lines
$O/famB bases ../../../../src/f2/bases3.txt ../../../../src/f2/bases.txt 40 19    # §2
$O/famB enum star 2 5 1 1             # 2d;  enum star|hook SPARES L LEAVES..  (SHOW=1 prints the lines)
python3 cover3.py $O/famB 18          # 2c
for i in 0 1 2; do $O/bal $i > $O/b$i; python3 solve.py $i $O/b$i $O/famB 18; done               # §4 (last number: largest b for brute force)
python3 serve.py 60 14                # §4, who gets out
```
