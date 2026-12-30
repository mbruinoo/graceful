# Referee A: tips and short legs, sections 1 to 3 of [src/tips/WRITEUP.md](../../../src/tips/WRITEUP.md)

**No statement for all sizes in sections 1 to 3 is false. Two steps about legs of 3 were backed only by a finite run; both are repaired in
full below. The path lengths listed as missing are failures of the method, not of (B): every one has a good line in every case I tried.**
Read against [README §24, §28, §29, §38](../../../README.md). I did not look for or open the other referee's report. Code:
[work_tips_A](work_tips_A/). It was written from the definitions, but I had read the worker's programs first.

| # | Statement | Verdict | Rests on |
|---|---|---|---|
| 1a | Nest: K legs of 2 on q at depth t = 0 or 1, every K ≥ 1, v stays on 0 | **NO GAP FOUND** | hand |
| 1b | For t ≥ 2 the bare nest fails, by t/2 lengths rounded down | **NO GAP FOUND** | hand |
| 1c | A path of 2t + 1 new nodes keeps depth t, so m → m + 2t + 1; leaves on v go on at the far end | **NO GAP FOUND** | hand |
| 2a | Pair swap: three nested pairs become two legs of 3; different d never meet | **NO GAP FOUND** | hand |
| 2b | Odd number of legs of 3: "a fixed change at the top (code)" | **GAP REPAIRED** | the text gives no change and no argument; repair 1, by hand |
| 2c | a legs of 2 and b legs of 3 fit whenever a ≥ 7b/2 + 22, t = 0, 1 | **GAP REPAIRED** | was only a run with b ≤ 30, a < 160; repair 2, by hand, with a better bound |
| 3a | A tip of H that comes off alone, not between q and the gap, still does after the legs, the added path and leaves on v | **NO GAP FOUND**, one word to add | hand, any depth, any filling |
| 3b | Table row 1: leg of 2 on v, every m except 2, 3, 6, every K ≥ 1 | **NO GAP FOUND** | hand, given three printed diagrams |
| 3c | Table row 2: leg of 3 on v, every m except 1, 2, 5, every K ≥ 1 | **NO GAP FOUND** | hand, given three printed diagrams |
| 3d | Rows 3 to 5: legs (5,3), (7,3), (3,3), and one leg of 4 to 10 | **NO GAP FOUND**, computer-assisted | 3a, start diagrams found by search, and the t = 2, 3 tables of section 4 |
| 3e | In the nest the leg 2y, y has a good tip exactly when s = 3y (K ≡ 1 mod 3 at t = 0, K ≡ 0 mod 3 at t = 1) | **NO GAP FOUND** | hand, written out below |

Not refereed: section 5, section 6, and section 4 beyond the check of its tables described below.

## The arguments, as I read them

**1a.** s = 2K + 2t + 1 is odd, so each pair i, s − i has one even slot. For t = 0 the slots are 1 to 2K and for t = 1 they are 2 to 2K + 1; both
hold the even numbers 2 to 2K once. The insides s − 2i, for i = t + 1 to t + K, are 2K − 1 down to 1, odd. Every old arc passes over the gap, so it grows
by 2K and stays longer than all new ones. q may stand on either side of the gap (count slots towards the gap), and q = v is allowed.

**1b.** The insides are still 2K − 1 to 1 for every t. The even slots from 2K + 2 to 2K + t are too long and the even lengths up to t are missing.

**1c.** The new slots, from q, are 2t+1, 2t, 2t+2, …, t+1, 3t+1; the lengths are 2t+1, 1, 2, …, 2t. Each of these arcs, and every old arc, passes over
the gap between 2t and 2t+1. The last node is on 3t+1, so t slots stand between it and that gap. A new leaf on v at the far end passes over the same gap and
does not change the depth of q.

**2a.** With d ≡ s mod 4 the numbers s − d, (s−d)/2, (s+3d)/2 are even, so they are the nodes joined to q. The lower slots d < (s−3d)/2 < (s−d)/2 are different
because 5d < s, and all are at least t + 1. The insides are d, 3d, s − 2d. Mod 4, d ≡ s, while 3d ≡ s − 2d ≡ −s, and s is odd, so d is never one of the
other two kinds. The remaining clash 3d = s − 2d′ would need 3d + 2d′ = s, but 3d + 2d′ < s.

**3a.** All old arcs keep their order by length and lie over the same old slots. The new arcs are shorter than every old arc, the tip's own included, and
lie between q and the far end of the new slots, so they do not pass over the tip. The bracket rule (T1, README §24) then reads the same.
*Word to add:* the tip must not be q itself. q can be a leaf of H, and once legs hang on it, it is not a tip. No row of the table is affected.
The exclusion is needed: in my runs a good tip between q and the gap was spoiled every time (602 of 602 on small hosts).

**3e, both directions.** Let the leg be x, z with x even, z odd, x + z = s, inside length d = |x − z|, also odd.
*If z comes off alone, s = 3z.* An arc from q to an even slot X lies over z exactly when X > z, and is longer than d exactly when X > d. These must agree for every
even X from 2 to 2K. If d and z were different, some even number would lie between them, and it is in that range, since d ≤ 2K − 1 and z ≤ 2K + 1. So d = z,
which gives x = 2z and s = 3z.
*If s = 3y, the tip y of the leg 2y, y comes off alone.* The arcs from q agree by the same line with d = z = y. A pair i, s − i with i < s/2 lies over y
exactly when i < y, and is longer than y exactly when s − 2i > y, which is again i < y. Every old arc is longer and lies over y. ∎ Also checked on every leg for
K = 1 to 120, wrong 0.

## Repair 1: an odd number of legs of 3

Let M = 2a + 3b, b odd, so M is odd. Start from the nest with one slot fewer; one slot and one length are left over.

**t = 0.** Put s = M ≥ 5. The nest i, s − i fills slots 1 to s − 1 with lengths 1 to s − 1. Slot s and length s are left.
Replace one leg of 2 by one leg of 3:

    out   2, s−2                 lengths  2, s−4
    in    s, s−2, 2              lengths  s, 2, s−4

Slot s and length s are now used and nothing else changed.

**t = 1.** Put s = M + 2 ≥ 25 and h = (s − 1)/2. The nest fills slots 2 to s − 2 with lengths 1 to s − 3. Slot s − 1 and length s − 2 are left. At the outside:

    out   2, s−2      s−3, 3      4, s−4         lengths  2, s−4 · s−3, s−6 · 4, s−8
    in    2, s−1      3, s−3      s−4, 4         lengths  2, s−3 · 3, s−6 · s−4, s−8

This frees slot s − 2 and length 4, and uses length 3 once too often. At the centre:

    h even   out   h, h+1        h+2, h−1            h−2, h+3        lengths  h, 1 · h+2, 3 · h−2, 5
             in    h, h−1        h+2, h−2, h+3       s−2, h+1        lengths  h, 1 · h+2, 4, 5 · s−2, h−2
    h odd    out   h+1, h        h−1, h+2            h−3, h+4        lengths  h+1, 1 · h−1, 3 · h−3, 7
             in    h−1, h        h+1, h−3, h+4       s−2, h+2        lengths  h−1, 1 · h+1, 4, 7 · s−2, h−3

In both cases the centre gives back 3, takes 4, and uses slot s − 2 and length s − 2. (In the last leg s − 2 − (h+1) = h − 2 and
s − 2 − (h+2) = h − 3, since s = 2h + 1.) The six legs taken out are different for s ≥ 25.

**Then swap.** The swaps of section 2 use the nest pairs with insides d, 3d, s − 2d. Take d ≥ 3 for t = 0 and d ≥ 9 for t = 1. For t = 0 the missing pair has inside
s − 4, and d < 3d < s − 2d ≤ s − 6. For t = 1 the missing pairs have insides 1, 3, 5 or 7, and
s − 4, s − 6, s − 8: here d ≥ 9, 3d ≥ 27, 3d < s − 2d ≤ s − 18, so none is touched. So 1 + 2j legs of 3 fit, where j is the number of d used. ∎

## Repair 2: the bound

Let k be b/2 rounded down. We need k values of d with d ≡ s mod 4, 5d < s and d at least the start value. The least such d is at most 3, 5, 5, 11 in the four
cases below, and they come in steps of 4, so it is enough that 5(start + 4(k − 1)) < s:

| t | b | s | worst first d | condition | enough |
|---|---|---|---|---|---|
| 0 | 2k | 2a + 6k + 1 | 3 | 20k − 5 < s | a ≥ 7k − 2 |
| 1 | 2k | 2a + 6k + 3 | 5 | 20k + 5 < s | a ≥ 7k + 2 |
| 0 | 2k + 1 | 2a + 6k + 3 | 5 | 20k + 5 < s | a ≥ 7k + 2 (k = 0: a ≥ 1) |
| 1 | 2k + 1 | 2a + 6k + 5 | 11 | 20k + 35 < s | a ≥ 7k + 16 (k = 0: a ≥ 10) |

All are at most 7b/2 + 13, so **a ≥ 7b/2 + 13 is enough** and the stated 7b/2 + 22 holds for every b. ∎ For b = 0 to 12 these are exactly the thresholds the run
finds (t = 1: 0, 10, 9, 23, 16, 30, 23, …).

**The bound is a limit of the rule, not of the problem.** Exact search: for t = 0 and 1 a filling exists for **every** pair (a, b) with 2 ≤ 2a + 3b ≤ 17 (32
pairs each), including a = 0. So "b = 2 needs 5" in section 2 should read "the rule needs 5".

## The ranges, one by one

* **K ≥ 1, depth 0 or 1:** right as stated. K = 0 is H itself.
* **K ≥ 3 at depth 2, K ≥ 4 at depth 3:** real limits of the method. Exact: with legs of 2 only, no filling for K = 1, 2 at t = 2 or K = 1, 2, 3 at t = 3.
* **Which rows need K ≥ 4:** legs of 4, 9, 10, (3,3), (5,3), (7,3) use depth 2 only, so K ≥ 3. Legs of 5, 6, 7, 8 need depth 3 for some m
  (5: m = 4; 6: m = 1, 3, 5; 7: m = 2, 4; 8: m = 1), so K ≥ 4 there. The first table's "3 or 4" should say this.
* **Missing m, first two rows** (2, 3, 6 and 1, 2, 5): right. No start with a good tip at depth 0 or 1, by two unrelated exact enumerations.
* **Missing m, other rows:** my search agrees with every entry I could reach (I searched to 17 nodes, so to m = 10 for a leg of 6, m = 9 for 7).
* **Are they failures of (B)? No case found.** An exact solver, each answer re-tested by deleting the tip, found a line with v on 0 and a tip of a leg on v coming off
  alone for all 20 missing entries, with every K from 1 to 10 (to 12 or 14 for legs of 2 and 3). One leaf on v was used (none for 3 and 3); more leaves can be added,
  so the answer holds for every number of leaves. The same holds for K = 1, 2, 3 in the other rows, m = 1 to 6. For larger K the missing m are undecided.
* **Five missing entries can be filled now.** The starts were searched without leaves on v, but v must carry a leaf in these rows. With one leaf inside the start,
  depth 2 is reached with a good tip (slots of v, path, leg, leaf):

  | leg | m | start |
  |---|---|---|
  | 2 | 6 | 0 · 9 4 5 3 6 2 · 7 1 · 8 |
  | 3 | 5 | 0 · 9 2 4 3 6 · 5 1 7 · 8 |
  | 5 | 3 | 0 · 9 2 6 · 5 3 4 1 7 · 8 |
  | 7 | 5 | 0 · 13 2 10 3 8 · 9 5 6 4 7 1 11 · 12 |
  | 9 | 1 | 0 · 7 · 11 2 8 4 5 3 6 1 9 · 10 |

  With the t = 2 table this gives every K ≥ 3, and the solver gives K = 1 and 2. So the missing lists shrink to 2, 3 (leg of 2), 1, 2 (leg of 3), 1 (leg of 5), 1 (leg of 7) and none
  (leg of 9), at the price of the table. Built and checked: 2,220 trees, K = 3 to 150, wrong 0. One reader so far.

## By hand, and by table

**By hand:** 1a to 1c, 2a, both repairs, 3a, 3e. Rows 1 and 2 of (B) add only six diagrams of 4 to 13 nodes, which a person can check.
**By computer-made table:** rows 3 to 5. They need (i) the start diagrams, each checkable but found by search, and (ii) the fillings for t = 2 and 3.
For (ii) I wrote my own check of [table.jsonl](../../../src/tips/table.jsonl): each slot and length is written as value + slope · n, the patch must use exactly the
slots of the pairs it replaces and return exactly their lengths, less the even slots above 2K, plus the small even lengths, all with equal slopes. Then
nothing depends on n. All 10 entries at t = 2 and all 8 at t = 3 pass, every class of K is covered, and
[small.txt](../../../src/tips/small.txt) fills the rest: every K ≥ 3 at t = 2, every K ≥ 4 at t = 3. The 48 entries for t = 4 to 9 pass too.

## Attempts to break the statements (own code, wrong 0 in all)

| What | Size |
|---|---|
| Nest | K = 1 to 800, t = 0, 1; for t = 2 to 9 and K to 200 it never works, as stated |
| Swaps, all d at once and random sets | every odd s from 7 to 1,599: 3,188 fillings |
| Mixed fillings, d chosen at random | 16,893, b to 150, a to 701 |
| Every line with a throat on 2 to 7 nodes, every q at depth 0 or 1, K = 1 to 4 | 79 lines, 1,868 trees; 3,398 good tips kept |
| Random hosts of 20 to 200 nodes with an α-labelling, with added paths, leaves on v, K to 400, b to 20 | 1,050 rounds, 2,155 trees to 1,019 nodes; 70,901 good tips kept |
| Rows 1 and 2 from the six printed starts | m to 40, 1 to 3 leaves, K = 1 to 12, 50, 200: 3,108 trees |

My first run on random hosts reported 423 lost tips. That was my own error: a tip spoiled in one step (it stood between q and the gap) was still marked good in the
next. With the mark updated after each step the same seeds give 0.

## Numbers of the write-up

**Re-run with the worker's programs, all the same:** 6,621 fillings and 4,000 whole trees to 309 nodes; the thresholds in a; 1,986 random swap sets; `tipstarts.sh`
(identical 197 lines) and `tipcover.py` (the missing lists); `check_tip.py 20000 3` (20,000 trees, 368 nodes, 23 leg sets, wrong 0) and 10,000 more with my seeds; 66 table entries;
`small.txt`.
**Not re-run:** `small.py` and `table.py` (they make the tables; I checked the tables instead), the exact largest t for K = 1 to 10 beyond t = 3, all of section 5 (which tip, `cover.py`,
`walls.py`, several bare legs), all of section 6, `check_any.py`. The Huang, Kotzig and Rosa citation was not opened.

## Wording to change

1. Section 2: print repair 1 and repair 2; say "the rule needs" for the small thresholds.
2. Section 3: "a tip of H **other than q**".
3. First table, last row: K ≥ 3 for legs of 4, 9, 10; K ≥ 4 for some m with legs of 5 to 8.
4. Section 3, missing table: "missing" is for starts without leaves on v; five entries go away with a leaf inside.

## Commands (in work_tips_A; binaries go outside the repository)

    for p in nest 0 1; do python3 run_rules.py $p; done
    python3 hosts.py small 7; for i in 1 2 3; do python3 hosts.py big 350 $i; done
    g++ -O2 -o /tmp/fe fillexact.cpp; for t in 0 1 2 3; do /tmp/fe 17 $t; done
    g++ -O2 -o /tmp/starts starts.cpp; python3 starts_in.py 17 | /tmp/starts > /tmp/so; python3 cover_m.py /tmp/so; python3 bylength.py
    python3 nesttip.py; python3 printed.py; python3 table23.py ../../../../src/tips 9 500; python3 extra.py ../../../../src/tips
    python3 except.py "2" 6 1 1 12 6        # legs, m, leaves, K from, K to, seconds; needs ortools
