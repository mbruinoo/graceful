# Taking off a piece instead of a leaf

Setting: v on slot 0, class A, at least two spares (leaves on v). A line is *universal* when every leaf other than a spare can, up to a symmetry of (T, v), be the last one added, alone or in a pair.
It is *par-universal* when every dot w ≠ v that carries a leaf has such a leaf, no symmetry used. T has *depth* d when d moves lead back from a universal line of T to the nearest smaller universal line.

**What was found.**

1. **A whole layer comes off at once, with nothing to choose.** Take one leaf from *every* leaf-bearing dot and close up: for 12,401 of 12,485 rooted trees on 15 dots some universal line becomes a universal line of the
   smaller tree. Take *all* leaves (spares apart): 12,324. The failing share falls from 13 to 15 dots, to 0.7 % and 1.3 %. As a statement about every tree it **Fails**, first at 9 on F(2; 1, 2) = `(()()((())(()())))` (§2).
2. **One line serves most of the trees above it.** Let S be T without its leaves. A single universal line of S extends to a universal line of 91 to 95 % of all T over S (means for S of 6 to 9 dots, T to 13). Lines with a throat are the best ones.
   For one leaf at a time this family shrank to nothing ([`src/bareleaf`](../bareleaf/WRITEUP.md) §5). For "every T over S" it still **Fails**, at S = `(()()(()()))` (§3).
3. **Two-stars lemma** (argued, all sizes, not refereed). If v carries two stars and spares and nothing else, no graceful line lets a leaf of each star peel alone, whatever the numbers of leaves. This extends the two-short-legs item of
   [README §28](../../README.md#28-twins-a-leaf-that-comes-off-cleanly-can-be-doubled-in-place) (§4).
4. **So the twin reduction does not close.** "U for trees with at most M leaves per dot gives U for all" cannot be had from the sibling lemma, for any M. What does hold is a reduction for one dot at a time (§5).
5. **Depth is 1 for every rooted tree with two spares to 15 dots except the two known at 13** (**Observation**). Both exceptions are explained line by line, and F(2; 1, 6) is the point where a regular family starts (§6).
6. **No kind of piece works for every tree.** At each size from 11 to 15 one or two trees resist a leaf, a star, a branch and both layers together. All but one of them are F(2; 1, b) or F(3; 1, b) with b even (§2).

**A correction for README §28.** It lists "every rooted tree with two spares has a *par-universal* line" as an Observation to 15. In that wording it **Fails** at 12: `(()()((())(())(())(())))` has 39 lines, all universal up to
symmetry, none par-universal ([`src/laststep`](../laststep/WRITEUP.md) §2 has the same tree). The form with symmetry is the one that stands to 15. All results here use that form unless they say par-universal.

**Argued** (written here, not refereed): the two-stars lemma (§4), the one-dot reduction (§5), the layer remark (§2). **Only checked**: everything else. Expected results, written first, are in [`expected.md`](expected.md);
the kills with their smallest trees are in [`kills.txt`](kills.txt).

---

## 1. Depth

`e1 15`: d = 1 for all rooted trees with two spares on 5 to 15 dots (12,486 at 15), except d = 2 for F(2; 1, 6) and d = 4 for `(()()((((((())(()())))))))`. The two are isolated: 14 and 15 dots have none.
So d looks bounded, but d = 1 is only existence. It says nothing about which leaf, and no rule for the leaf works at 13 ([`src/bareleaf`](../bareleaf/WRITEUP.md) §4).

## 2. Pieces

A piece *works* for T when some universal line of T, with the piece deleted and the gaps closed, is a universal line of what is left. Number of rooted trees where it works:

| dots | trees | one leaf, some choice | all leaves of one dot, some choice | same, every choice | proper branch, some choice | one leaf per dot | all leaves |
|---|---|---|---|---|---|---|---|
| 11 | 285 | 280 | 278 | 246 | 275 | 281 | 279 |
| 12 | 718 | 709 | 706 | 606 | 705 | 705 | 703 |
| 13 | 1,841 | 1,828 | 1,818 | 1,570 | 1,820 | 1,815 | 1,810 |
| 14 | 4,765 | 4,741 | 4,721 | 4,043 | 4,730 | 4,718 | 4,698 |
| 15 | 12,485 | 12,450 | 12,410 | 10,530 | 12,408 | 12,401 | 12,324 |

The star (no leaf besides spares) is left out. "One leaf" means a single deletion of a leaf that is not a spare; a move back may also be a pair or a spare, which is why this column is below 100 % where d = 1.
A branch that is everything but the spares is not counted, since a bare star is always universal.

* **Why the layers matter.** Every other column needs a choice of piece; the last two have none. A failing layer is almost never broken: at 15 dots only 4 (one per dot) and 22 (all) of the failures leave a line that is not graceful.
  The rest leave a buildable line that is not universal.
* **It is existence, not a habit.** The mean share of universal lines of T that restrict to universal lines falls: 39, 34, 31 % (one per dot) and 32, 27, 24 % (all) at 12, 13, 14 dots.
* **Layer remark** (argued). *If every leaf in a set D peels alone from L, then L − D is graceful, and the leaves of D can be taken off in any order.* Taking one out keeps the other brackets in order of length, so the others still peel alone
  (step 2 of the sibling lemma, README §28); repeat. ∎ By §4 many trees have no line where one leaf of every dot peels alone, so this explains only part of the table.
* **Together** the pieces leave one tree at each of 11, 12, 13, 14, and two at 15: F(2; 1, 4), F(3; 1, 4), F(2; 1, 6), F(3; 1, 6), then F(2; 1, 8) and `(()()((()()()()())(()(()))))`.

**Chains.** *Hc*: universal, and the restriction by one leaf per dot is Hc again, down to the star. *Hd*: the same with all leaves. *H\**: some step of any kind (leaf, true pair, star, layer) leads to an H\* line.

| dots | trees | Hc | Hd | Hc or Hd | H\* missing: 2 spares | 3 spares | 4 or more |
|---|---|---|---|---|---|---|---|
| 11 | 286 | 279 | 275 | 280 | 3 | 0 | 0 |
| 12 | 719 | 687 | 686 | 701 | 5 | 0 | 0 |
| 13 | 1,842 | 1,735 | 1,744 | 1,792 | 11 | 0 | 0 |
| 14 | 4,766 | – | – | – | 22 | 2 | 0 |

For Hc and Hd the failing share grows from 10 to 13 dots, so pure layer chains look like a dying rule. "Three spares give H\*" lived to 13 and **Fails** at 14 on two trees, which are the two trees of depth 2 and 4 with one more spare.

## 3. One line for all T over S

T is *over* S when S is T without its leaves (spares kept). For each universal line z of S, count the T over S, to 13 dots, that have a universal line restricting to z.

| dots of S | trees S | T over S, mean | covered by the best single z | by all z together | S where one z covers all |
|---|---|---|---|---|---|
| 5 | 2 | 30.0 | 1.00 | 1.00 | 2 |
| 6 | 4 | 58.0 | .95 | .98 | 2 |
| 7 | 9 | 63.6 | .95 | .97 | 6 |
| 8 | 20 | 43.8 | .91 | .98 | 9 |
| 9 | 47 | 16.9 | .93 | .98 | 26 |

With one leaf per dot the best single line covers 1.00, .99, .97, .93 at 6 to 9. For larger S the horizon of 13 dots hides most T, so the last rows are generous.

*Which z?* Mean coverage of universal lines at 7, 8, 9 dots: **.91, .84, .79 with a throat** (a gap under every bracket) against .59, .52, .53 without; .86, .83, .82 if every dot that must get a leaf has a port, against .59, .53, .54.
When S is v with one leg and spares, the zigzag line covers every T: these T are the caterpillars with v at an end of the spine (Rosa's α-labelings, 1967, see the throat corollary in [`src/bareleaf`](../bareleaf/WRITEUP.md) §3).
So the first level is understood; the next, S a caterpillar and T a lobster, is where the coverage first drops.

## 4. The two-stars lemma

**Lemma.** *Let T be v with neighbours u₁ and u₂, a ≥ 1 leaves on u₁, b ≥ 1 leaves on u₂, and any number of leaves on v. In a graceful line of T with v on slot 0, a leaf y₁ of u₁ and a leaf y₂ of u₂ never both peel alone.*

Slots 0..N, lengths 1..N. Write u for the slot of a dot as well, eᵢ = |uᵢ − yᵢ|, and let e₁ < e₂. T1 (README §24): yᵢ peels alone iff exactly the brackets longer than eᵢ pass over it.

1. A neighbour of v on slot x has a bracket of length x. All N slots and all N lengths are used once, so the set Z of slots holding leaves of the two stars is also the set of lengths of the stars' brackets.
2. y₂'s bracket is the longer, so it passes over y₁, and y₁'s does not pass over y₂. Exactly N − eᵢ brackets pass over yᵢ.
3. **Suppose y₂ > u₂.** Then u₂ < y₁ < y₂ and e₂ = y₂ − u₂. If u₁ > y₂, y₁'s bracket passes over y₂, against 2. So both u's lie left of y₂, and a bracket over y₂ must end on a slot to the right of y₂, one bracket per such slot. That is
   at most N − y₂ brackets, but 2 asks for N − y₂ + u₂. Contradiction.
4. **So y₂ < y₁ < u₂. Suppose u₁ < y₁.** As y₁'s bracket does not pass over y₂, y₂ < u₁. The bracket v–u₁ passes over y₂, so u₁ > e₂. It does not pass over y₁, so u₁ < e₁. Then e₂ < u₁ < e₁, a contradiction.
5. **So y₂ < y₁ < u₁, u₂,** and yᵢ + eᵢ = uᵢ. Take i and a neighbour of v on slot x. Its bracket passes over yᵢ iff x > yᵢ, and iff x > eᵢ. So no neighbour of v lies between yᵢ and eᵢ: that whole interval, ends included, is in Z.
6. Let rᵢ be the number of elements of Z below yᵢ, and z = a + b. Over yᵢ pass: the brackets of the neighbours of v right of yᵢ, that is N − yᵢ − (z − 1 − rᵢ), and the brackets of the rᵢ star leaves left of yᵢ (both u's are right of it).
   Star leaves right of yᵢ do not count. So N − eᵢ = N − yᵢ − (z − 1 − rᵢ) + rᵢ, or eᵢ = yᵢ + (z − 1 − 2rᵢ).
7. By 5 the elements of Z from yᵢ to eᵢ are consecutive slots, so by 6 eᵢ has z − 1 − rᵢ elements of Z below it: yᵢ and eᵢ are mirror images in the order of Z.
8. Both intervals are therefore centred in Z, and one contains the other. In the larger one Z is a run of consecutive slots, so all mirror pairs in it have the same sum. Hence u₁ = y₁ + e₁ = y₂ + e₂ = u₂, a contradiction. ∎

*Checks.* `twostar 15`: every graceful line of every such tree to 15 dots (13,527 lines), none with both. The cases a = b = 1 are README §28. *Sharp:* with five stars of one leaf it **Fails** at 11 dots, on the line 0-1 5-7 3-6 0-4 0-5 0-6 1-8 2-10 0-9 0-10
(leaves on 3 and 8); no other buildable line of any number of stars on v fails to 11. *Same thing one step lower:* in F(j; a, b), where c carries the two stars, no line lets both peel alone in the 38 trees tried (a = 1, 2; j = 2 to 18 dots, j = 3, 4 to 14 dots).
**Observation**; no argument. No literature search was made for the lemma.

## 5. What twins reduce, and what they do not

**One-dot reduction** (argued from README §28 and [`sib_A.md`](../../tools/meet/referee/sib_A.md); the pair condition in (b) is the one marked there as an Observation with one reader). Let f ≠ v carry a leaf. Call a universal line of (T, v) *f-good* when

* (a) a leaf y of f peels alone, the rest buildable;
* (b) every other leaf-bearing dot, up to symmetries that fix f, has a leaf that peels alone, or in a true pair after which y still peels alone.

*If (T, v) has an f-good line, then T with any number of further leaves on f, and any number of further spares, has a universal line.*

1. Put a twin y′ beside y. By the sibling lemma y and y′ peel alone and so does every other leaf that did.
2. A pair as in (b) still peels, since y peels alone after it. After the pair, y still peels alone on the new line, by the sibling lemma applied to the line without the pair. So (b) holds again, and the step repeats.
3. A symmetry of T that fixes f is a symmetry of the larger tree.
4. A spare on the far end is a bracket over everything and changes no peel. ∎

`onefat 13`, exactly two spares: (T, f) with an f-good line.

| leaves on f | 12 dots | 13 dots |
|---|---|---|
| 1 | 713 of 737 | 2,054 of 2,113 |
| 2 | 255 of 259 | 732 of 737 |
| 3 | 87 of 90 | 257 of 259 |
| 4 | 32 of 32 | 87 of 90 |

Each good pair gives an infinite family with universal lines. But a base with few leaves on f is not always there: for f the large star of F(2; 1, b) there is none for b = 2 to 6, since the other star has to come alone at x, and then (§4, last remark) f cannot.

**Core with at most M leaves per dot.** To shrink all dots to M leaves at once, *every* dot with M leaves must have a leaf that peels alone from the same line. Trees with two spares having such a line, with (b) for the rest, at 14 dots:
164 of 624 (M = 1), 1,141 of 1,252 (M = 2), 641 of 656 (M = 3), 251 of 253 (M = 4). By the two-stars lemma v with two equal stars never has one, so the reduction **Fails** for every M. In particular cores with one leaf per dot are the worst choice, not the
natural one: three quarters of them have no usable line.

*What remains of the idea.* A smallest counterexample to U has no dot f with two or more leaves for which T minus one of them has an f-good line. That is all the sibling lemma gives.

## 6. The two bad trees

**F(2; 1, 6).** It has four lines, one universal: 9-10 10-12 7-10 2-6 5-10 4-10 3-10 0-8 1-10 2-12 0-11 0-12. This is the written-out line of [`src/laststep`](../laststep/WRITEUP.md) §3, b even, at its smallest size (b ≥ 6).
The leaf of the small star comes off alone; after that the dot it hung on is itself a leaf, and nothing takes it off. The leaves of the big star come off only in pairs, one from slots 3, 4, 5 and one from the right half, where there is only slot 7.
After the pair no right leaf is left, so the remaining four are stuck. For b = 8 the right half has two leaves (8 and 9), for b = 10 three, in general b/2 − 2. One is left over from b = 8 on, and all the pairs then lead to
par-universal lines (static peels, `feven.py`). For b odd the written-out line has such a step too. Together: a step for every b from 5 to 31 except 6. So b = 6 is not special in shape: it is the first member of the regular family, and the smaller F(2; 1, 4) lives on a sporadic line.
`e1` confirms depth 1 for all other b that fit in 15 dots, with buildable lines.

**`(()()((((((())(()())))))))`** is F(2; 1, 2) with a stem of four more dots. Twelve lines, three universal, five last moves in all. Each one leaves a dot with a single leaf that cannot come off: the small star's, or what is left of the big one.
The stems one longer and two longer have depth 1 again.

*Common reason.* Both trees have two unequal stars on one dot, where the two stars never peel alone together, so at least one is served by pairs only, and a pair uses up its partner. When a star has one partner left, the step is blocked. This explains the
two trees; it is not a criterion.

## 7. Larger trees

`bigL` looks for one line L with L and L minus the layer both par-universal (static peels: the rest graceful, not checked to be buildable), 20 s a tree at 30 dots, 40 s at 50. Every hit was re-checked by `chkL.py`.

| dots, kind | one leaf per dot | all leaves |
|---|---|---|
| 30, random | 4 of 8 | 3 of 8 |
| 30, lobsters | 2 of 8 | 3 of 8 |
| 30, spiders | 3 of 8 | 3 of 8 |
| 50, random | 0 of 4 | 0 of 4 |

Trees not found are undecided. The runs shared the machine with others, so the counts are low rather than high.

## 8. What this leaves

* **Worth trying.** The layer step as an induction on height: S is T without its leaves, and a throat line of S covers most T. The missing piece is a rule for the T that a throat line does not reach, starting with S a caterpillar.
* **The F shape needs its own argument.** It is behind every tree here that resists all pieces. Universal lines for F(2; a, b) for all a, b would remove the smallest obstructions to every rule in §2.
* **Not covered.** Fewer than two spares, where universal lines need not exist.

## 9. How to run

```sh
cd src/pieces; mkdir -p out          # g++ and Python 3; networkx only for layer.py's tree generator
for p in restrict e1 core onefat omni hered mixed bigL twoalone; do g++ -O2 -march=native -pthread -o $p $p.cpp; done; g++ -O2 -march=native -o twostar twostar.cpp
g++ -O2 -march=native -pthread -o out/fam ../laststep/fam.cpp
./restrict 13 out/r13.txt; python3 an.py out/r13.txt; python3 chkr.py out/r13.txt 12     # §2 (6 s); the last is a separate check, 10,513 rows, 0 bad
./restrict 15 out/r15.txt; python3 an.py out/r15.txt     # §2, 15 dots (several minutes, about 6 GB); ./restrict 14 takes 30 s
./hered 13; ./mixed 14                                   # §2, chains (7 s, 40 s)
./omni 13 9 d out/cov_d.txt; ./omni 13 9 c out/cov_c.txt; python3 cov.py out/cov_d.txt   # §3
./twostar 15; ./twoalone 11 2                            # §4
(python3 ../laststep/famgen.py 2 1 1 2 18; python3 ../laststep/famgen.py 3 1 1 2 14; python3 ../laststep/famgen.py 4 1 1 2 14) | grep -v '()(())*$' > out/fin.txt; ALL=1 ./out/fam < out/fin.txt | python3 fatf.py
./core 14 out/core14.txt; ./onefat 13 out/onefat13.txt   # §5 (20 s, 7 s)
printf '%s\n' '(()()((())(()()()()()())))' '(()()((((((())(()())))))))' | ./out/fam 99 | python3 bad.py; python3 feven.py 30     # §6
./e1 15                                                  # §1 (run beside other jobs, up to an hour; about 5 GB)
bash big.sh                                              # §7 (6 min)
```

Saved to the scratch store under runs `src/pieces: …`: 32,490 rows of kind `piece` (every piece of every tree to 13 dots, with d and one larger and smaller line), 1,123 rows of kind `line` (universal lines of S with their coverage),
17 kills, and the bulk file `pieces/restrict15.txt.gz` (276,205 pieces to 15 dots).
