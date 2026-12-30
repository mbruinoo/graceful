# Why the largest demand sits on an end dot

**What was found.**

1. **The order matters more than the end dot.** Take one fixed placing order and ask whether any chain follows it. On
   random 16-dot trees, "always hang the next dot on the placed dot with the largest demand" works for 99 of 100 trees
   in class A and 92 of 100 in class N. A random order works for 72 and 48, "smallest demand first" for 38 and 31. No
   condition on the line is used. **Observation** (sampled, §4).
2. **A one-sentence rule read from the tree alone: heaviest branch first.** Root T at a centroid and place the dots in
   decreasing order of the size of the branch hanging from them, ties free. Such a chain exists for every tree on
   n ≤ 18 dots in classes B and A, and n ≤ 16 in class N, including the 14-dot tree that breaks rule M there.
   **Observation** (those bounds). In class N it **Fails** at 17, on one tree. In class A it **Fails** by 50 dots: 4 of
   30 random trees have no such chain. With slack 2 (a dot
   may go early if its branch is within 2 of the largest one missing) class A builds 30 of 30 at 50 dots, 0.2 s each on
   average. At 100 dots no version helps (§5).
3. **A chain never has to cover an end dot.** If a line with v on an end dot can be built, it can be built with v on
   that end from the first edge on. A short argument is written in §2; it is **not refereed**.
4. **An induction hypothesis that survives.** If v has at least two leaf children, then any other leaf y of T can be
   the last dot added, with v on its end dot through the whole chain (class A). **Observation**: every tree T, v and y
   with n ≤ 15, and 30 of 30 random cases at 50 dots. If true for all sizes it makes every tree with two leaves on a
   common dot graceful. The step is not proved; §3 says exactly which one.
5. **Ports rescue class N.** "Some dot of largest demand has a port" holds for every tree with n ≤ 15 in class N, where
   M fails at 14. **Observation** (n ≤ 15).

**What this says about M.** Not a proof, and not the explanation expected. M keeps the big demand off the inside of the
line, and the evidence points to *serving* the largest demand early as the useful part. M and "heaviest branch first"
are separate routes: required together they **Fail** at 12 dots in class A, on 6 trees. Class A also has much slack at
these sizes, so a rule that leaves many orders open can survive to 17 without being close to a reason.

Expectations were written before most runs in [`expected.md`](expected.md), wrong ones included. Two exceptions: the
expectation for the static table (§3) was logged together with its result, and none was written for the first
comparison of order types (§4).

---

## 1. Setting

Lines, sorted gaps, ports and classes T, N, B, A are as in README §24–26. The **demand** of a placed dot v is the number
of missing vertices of T whose path to the line enters it at v. **Rule M** (found by the early-game worker,
`src/opening/`): on every line an end dot has the largest demand. A **spare** of v is a leaf child of v.

*Later:* rule M **Fails** in class A at 29 nodes, the spider with legs of 4, 12 and 12 nodes (ledger row 79 of
[`FINDINGS.md`](../../tools/meet/FINDINGS.md); README §27).

Reproduced here with this folder's code: M in class N holds for all trees with 9 ≤ n ≤ 13 and fails at 14 on exactly one
tree, `1-0 1-2 0-8 2-3 3-4 3-6 4-5 6-7 8-9 9-10 9-12 10-11 12-13`. In B and A it holds at n = 14, 15, 16. The reported
bound 17 for M in A follows from §4 (a stricter rule holds there); 17 in B was not re-run.

## 2. Three facts for all sizes

*Arguments written here, not refereed.*

**Ends are joined.** On a graceful line of m dots the bracket of length m − 1 joins the two end dots. So a new end dot
hangs on the opposite end, and taking the other new dot out of a two-leaf move that makes a new end leaves a graceful
line: every change of ends is an end insert.

**Fixed-end lemma.** *Let X be T, N, B or A. If a line L with v on an end dot has a chain in X, it has one with v on
that end on every line.*

1. Induct on the number of dots. If v is on the start edge and is never covered, there is nothing to do. Otherwise take
   the last time v became an end: v was hung on the opposite end u, outside a line L′ having u on an end.
2. L′ is smaller, so it has a chain in X that keeps u on its end.
3. Hang v on u outside every line of that chain. Every old length stays, and one new longest bracket is added that
   passes over every other dot. So graceful lines stay graceful, one-band lines stay one-band with the same band, and
   each move stays in X.
4. The new chain starts at the edge v–u, reaches L′ + v with v on its end, and continues to L as before. ∎

Check: the tables of §3 made with the root fixed (`FIX=1`) equal the free ones for m = 5 to 12, with exactly twice as
many lines (each line counted once per end).

**M-chains are heavy walks.** *In an M-chain an end is covered only by a child c of the opposite end u, and the covered
dot never had the largest demand.* After the move the ends are u and c, with demands dem(u) − |c| and |c| − 1, where |c|
is the size of the branch at c. Both are below the old dem(u), and by M the covered dot's demand is at most one of them.
So the heavy role passes only from a dot to its own child. ∎

## 3. The rooted form

By the first two facts a build is about a **rooted** tree (S, v), with v on slot 0 throughout. `lines.cpp` and
`rooted.cpp` enumerate all buildable lines of all trees at once (39,810,674 lines on 15 dots).

**Which roots can be on an end?** Rooted trees with no line having the root on an end dot:

| dots | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|
| no graceful line at all (`static.cpp`) | 1 | 1 | 3 | 3 | 4 | 5 | 9 | – |
| none buildable in A | 1 | 1 | 3 | 3 | 6 | 7 | 13 | 14 |
| none buildable in N | 1 | 1 | 3 | 4 | 9 | 14 | 27 | 50 |

The static ones are double stars seen from the middle dot, or from a handle on it. They look like the family Van Bussel
conjectured to be the only exceptions (README §24); that match was not checked against his definition. In class A, **no
exception up to 13 dots has a spare at the root**. Class N has one at 12 dots, with one spare. In class T, exceptions
occur for every number of spares seen (up to 5).

**The step.** LAST(j): for every T, v and leaf y ≠ v such that v has at least j spares other than y, some chain adds y
in its last move (alone or in a pair) and ends with v on an end dot. PORT(j): for every S, every v with at least j
spares, and every other dot w, some buildable line has v on an end dot and a port for w.

| statement | result |
|---|---|
| LAST(1), class A | **Fails** at 12 (one case) and 14 (two); no failures at 13 and 15 |
| LAST(2), class A | **Observation**, n ≤ 15. At 50 dots: random 30/30, lobsters 12/12, spiders 7/12 (5 undecided) |
| LAST(2), class B | **Observation**, n ≤ 15 |
| LAST(2), class N | **Fails** at 13 |
| PORT(2), class A | **Fails** at 9 |
| PORT(3), class A | **Observation**, n ≤ 15. At 50 dots 28/30, 2 undecided |
| PORT(3), class B | **Fails** at 12 |

Attack on the family behind the small failures, F(j; a, b): v with j leaves, joined to c, and c joined to two hubs with
a and b leaves. For a ≤ 4, b ≤ 9, LAST(2) with j = 2 was found in every case but F(2; 1, 9), undecided after 50 s, and
PORT(3) with j = 3 in every case.

**Attempt at an induction, and where it stops.** Let P(T) be LAST(2) in class A for all v and y in T.

1. *Base.* T is a star with centre v and its leaves: end inserts build it.
2. *Reduction.* By the fixed-end lemma, v is on slot 0 all the way, so T − y (or T minus the pair) is the same kind of
   object with the same root.
3. **Not proved.** P(T − y) supplies lines of T − y for each choice of *its* last leaf. The step needs one with a gap
   that accepts y, or a line of T minus a pair that accepts the pair. Nothing here shows it exists.
4. *Consequence if it did.* Every tree with two leaves on a common dot would be graceful. Trees with at most one leaf
   per dot would need the weaker root statement above, with one spare.

Spares do not help by themselves. Leaves of v beyond the last other dot are **inert** for an insert among the earlier
slots: t of them raise both the shadow count of a gap and the number of dots by t, so the required distance is
unchanged. In agreement, putting j = 0, 1, 2, 3, 4 spares on v first and then following a random order gives 72, 67, 62,
63, 61 buildable of 100 (16 other dots). The strength of LAST and PORT comes from choosing a new line for each y.

## 4. Port rules, normal forms, and the control

**Ports** (all trees; "holds" is **Observation** to the size given):

| rule on every line but the last | N | B | A |
|---|---|---|---|
| M: an end dot has the largest demand | fails 14 | holds 16 | holds 16 (17, below) |
| some dot of largest demand has a port | holds 15 | holds 14 | holds 14 |
| every dot of largest demand has a port | fails 14 | holds 14 | holds 14 |
| every waiting dot has a port | fails 9 | fails 9 | fails 9 |
| every dot of demand ≥ 2 has a port | fails 12 | fails 13 | fails 13 |
| every dot of demand ≥ 3 has a port | fails 15 | holds 14 | holds 14 |

The failures for thresholds 2 and 3 are hubs with three equal or nearly equal stars, so a larger fixed threshold is
expected to fail later on the same shape.

**Normal form.** M can be tightened far in class A. All five together hold for every tree with 8 ≤ n ≤ 17 (48,629 trees at
17), and in class B for n = 14, 15, 16: rule M; start at a centroid; each dot's children placed smallest branch first; the
heavy role passes from u to c only when u misses nothing else; at most two interior dots waiting. **Observation**. Each
also holds alone with M to 14. Tighter still: at most one interior dot waiting **Fails** at 13 (the spider S(4,4,4));
starting at a leaf **Fails** at 10. At 50 dots (30 random trees, 8 s): M alone 30, all but the last condition 27, all
five 19; the others are undecided.

**Is it the reserve at the end?** Percentage of live lines, all trees on 11 dots, class A, 4 dots missing (`mine.cpp`):

| end demand | interior maximum 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 0 | 93 | 69 | 54 | 44 |
| 1 | 99 | 85 | 61 | – |
| 2 | 97 | 89 | – | – |
| 3 | 94 | – | – | – |

Read down, the reserve helps up to about 2. Read across, trapped demand hurts at least as much.

**Control: one fixed order.** 100 random 16-dot trees, one order each, decided by building every line the order allows,
up to 2,000 lines per size (`width.cpp`; beyond the cap a failure could be a missed chain):

| order | buildable, A | buildable, N | median lines kept at 14 dots, A |
|---|---|---|---|
| random, random start | 72 | 48 | 9 |
| depth first | 50 | 40 | 2 |
| breadth first | 86 | 67 | 19 |
| centroid start, smallest demand first | 38 | 31 | 1 |
| centroid start, **largest demand first**, small branch first | 99 | 92 | 68 |
| the same, large branch first | 100 | 96 | 73 |
| centroid start, **largest branch first** | 100 | 94 | 64 |

At 24 dots (300 lines kept) largest demand first builds 35 of 40 and random 12 of 40. At 32 (200 kept) it is 6 of 16
against 0 of 16. These are lower bounds, because lines were dropped.

## 5. Heaviest branch first

**Rule BIG(s).** Root T at a centroid. On every line, no missing vertex has a branch larger than the smallest placed
branch plus s.

BIG(0) passes through fixed subtrees of T: all vertices with branch size at least k, for k going down to 1. The last of
these stages adds the leaves to T minus its leaves.

| | N | B | A |
|---|---|---|---|
| all trees, s = 0 | holds n ≤ 16, **fails at 17** (one tree) | holds n ≤ 18 | holds n ≤ 18 |
| 50 dots, 30 random, s = 0 | 8 found, **14 have none**, 8 undecided | – | 26 found, **4 have none** |
| 50 dots, s = 1 / 2 | 12 / 10 found, 1 has none each | – | 28 / 30 found |
| 50 dots, s = 3, 5 | – | – | 30, 30 found |
| 100 dots, 20 random, 9 s, s = 3 / 6 / 12 | – | – | 1 / 0 / 0 found, rest undecided |

`chkbig.py`, which shares no code with the search, re-checked the class N chains found for all 4,460 trees on 13 and 14
dots: gracefulness, leaf inserts, the near-miss condition, and BIG. None was bad.

The class N failure at 17 is `1-0 1-2 0-10 2-3 3-4 3-7 4-5 4-6 7-8 7-9 10-11 11-12 12-13 12-15 13-14 15-16`. The search
is exhausted after 496 nodes, with either move generator. M fails on it in class N as well; slack 1, or class B or A, gives
a chain. (The bounds 16 in B and 18 in A follow from N and B: every N move is a B move and every B move is an A move.)

The order leaves ties free, so this does not contradict README §24, where *fixed* orders read from the tree fail by
n = 15. The smallest tree with no BIG(0) chain in class A was not located.

The 100-dot expectation (17 of 20) was badly wrong: at that size the search stalls near the end as before, and M alone
also finds 0 of 20 in 9 s.

## 6. What to try next

* A slack that grows with the tree: BIG(s) with s a fixed fraction of the current branch size, instead of a constant.
* The leaf stage alone: for which trees S does some buildable line of S accept every way of hanging one leaf on each of
  a set of dots? BIG(0) needs this at its last stage.
* The four 50-dot trees with no BIG(0) chain in class A: at which branch size does the order die?

## 7. How to run

```sh
cd src/whyend; mkdir -p out          # needs networkx for the tree files
for n in $(seq 5 18); do python3 ../gentrees.py $n | awk '{s=""; for(i=1;i<=NF;i+=2) s=s $i "-" $(i+1) " "; print s}' > out/trees$n.txt; done
for p in wy lines rooted static rbig mine order width; do g++ -O2 -march=native -o $p $p.cpp; done
./ex.sh N M 9 10 11 12 13 14                          # §1; any rule of rules2.h / staterules.h (P1, Pall, Pge=t, BIG=s, ...)
./ex.sh A M,asc,clean,startcen,W=2 15 16 17           # §4 normal form
./ex.sh N BIG 5 6 7 8 9 10 11 12 13 14 15             # §5; ./ex2.sh N BIG 16, ./ex2.sh B BIG 17 (dive, then restarts)
./lines 13 3; for m in 6 7 8 9 10 11 12; do ./static $m; done       # §3 first table
./rooted 15 3; FIX=1 ./rooted 12 3                    # §3 step table (15: about 12 min, 3 GB)
python3 famF.py 2 4 9 > out/F2.txt; ./par.sh A 50 out/F2.txt         # §3 attack; F3 with the extra argument lastsingle
split -n r/4 out/trees11.txt out/mm_; for f in out/mm_??; do ./mine A < $f > $f.t & done; wait; python3 tab.py out/mm_*.t
./order A 16 100 1 rand; ./width A 16 100 1 big 2000  # §3 spares, §4 control
python3 ../bigbuild/gen.py random 50 30 77 | sed 's/^/-1 -1 /' > out/m50.txt; ./par.sh A 3 out/m50.txt BIG=2
python3 rgen.py random 50 30 79 last 2 > out/k50.txt; ./par.sh A 10 out/k50.txt                  # LAST(2) at 50
./wy N --exhaust --cap 60 --rule BIG --chain out/c14.chain < out/trees14.txt; python3 chkbig.py out/c14.chain near
```

`big.sh` uses the benchmark driver of `src/endgame`, whose first restart can ignore a start rule (its re-check then
prints BADCHAIN). `rbig` does not have that problem and is what the 50- and 100-dot numbers above use.
