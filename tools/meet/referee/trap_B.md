# Referee trap_B: the zigzag trap, `src/pdtower/WRITEUP.md` §4

**Result.** The trap holds. The delicate step (d), *for every r ≥ 11 a tower that leaves the zigzag at r nodes adds at most 6 more nodes*, is
right: I re-derived it for all r by a different method, before opening `symb.cpp`, and the case list of `symb.cpp` is complete.
The conclusion follows, with one condition the write-up should say out loud: **the property must be asked at *every* node v of largest degree.**
If it is asked only at *some* such node, paths refute nothing (put v next to an end of the path). The three-legged spiders with legs a, 7, 1 (a ≥ 94)
repair this, because there v is the only node of largest degree; I checked that family for all a as well.

Refereed text: [`src/pdtower/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdtower/WRITEUP.md) §4. My code:
[`work_trap_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_trap_B). I did not read `trap_A.md`.

| claim | verdict |
|---|---|
| (a) an open line is reached only from an open line | **NO GAP FOUND** |
| (b) the open lines of a path are Z and Y; of a spider with K legs, K lines | **NO GAP FOUND** |
| (c) a ≤ (start) + 4Δb + 3 | **GAP REPAIRED**: an empty leg, and the leaving step itself, are not covered by the words given (§2) |
| (d) at most 6 more nodes, every r ≥ 11, paths | **NO GAP FOUND**. Computer-assisted for all r; two independent programs, and mine decided alike by two solvers (§3) |
| the case list in `symb.cpp` | **complete** (§4) |
| (d) table for r = 3 to 10, and the values of r with exactly 6 | agrees: r = 3 to 60 with up to 12 nodes added, r = 11 to 420 with up to 9 |
| legs a, b with b ≥ 8, a ≥ 4b + 13: no tower | **NO GAP FOUND**, given (c) as repaired |
| finitely many base cases do not help | **GAP REPAIRED**: true for "every v of largest degree"; for "some v of largest degree" paths do not show it, the spiders a, 7, 1 do (§5) |
| legs a, 7, 1 for every a ≥ 94: no tower | **NO GAP FOUND** (own program, every r ≥ 60, plus (c) below 60). The same for a, 8, 1, a ≥ 98 |

Not refereed: the table of shares for the other short legs, the 6, 1 list, the "13 / 15 nodes" remarks for three legs, and §§1–3, 5, 6.

---

## 1. Steps (a) and (b)

**(a) NO GAP FOUND.** Read with v on slot 0 and steps "one leaf" or "two leaves, both hung on old nodes" (T4: neither is the other's parent).
* No gap under every bracket before: a bracket that misses a gap misses every piece of it, and it also misses the new space outside the last node.
* The three places a length-1 bracket can come from are all there are: the old u–w; a new node in g; a new node outside g. In the last case the new
  bracket misses g completely, while u–w allows a common gap only inside g. Right.
* "v beside g happens only to 3 nodes": if u = v then g is beside slot 0, all brackets start at v, the tree is a star and w is a leaf. That line is
  open already, so it is not in the case being treated. This wording works for every size and for spiders.
* True pairs are a special case (neither leaf comes off alone). The argument, and all my programs, allow every pair.

**(b) NO GAP FOUND.** With g between u and t, a length-2 bracket over g is u'–t or u–t', so it ends on u or on t; t is a leaf, so on u. Taking t off
lowers every other bracket by 1, because each passes over g and none ends on t. If u ≠ v it had exactly these two brackets, so it is now a leaf on the
length-1 bracket. v is never the t that is taken off unless there are 2 nodes. The way back is forced: the next node goes into g, on the last tip.
For spiders the end is a star with 1 to K leaves, hence K lines once the size is large enough.

## 2. Step (c): GAP REPAIRED

The path law gives: after a leaf that is not special, at most 2 more; the tip of a leg on the last slot can take one leaf first, so 3. Two cases are missing.

1. **An empty leg.** Its "tip" is v itself, an end node, and the path law allows any number there. *Repair for paths:* it never happens.
   **If v has degree 1 and sits on slot 0, the line is Z.** The longest bracket joins the two ends, so v's only neighbour is on the last slot; take v off;
   what is left is a graceful line of a path with its first node on an end slot. Repeat. ∎ So a line that is not open has both legs non-empty.
   For three or more legs an empty leg can occur. There the first leaf on v makes a new tip, which is not special or is on the last slot, so the run is at most 1 + 3 = 4,
   once per leg. A leg that starts empty then has at most 4Δ + 4 nodes, Δ being the nodes the other legs get. This is below every bound used, since those start from a leg of at least 1 node.
2. **The leaving step.** The count is made "from the line where it leaves", and that line is open, so (c) as stated does not cover the first step. *Repair for paths:* the
   first step never puts a single leaf on the zigzag's tip. From Z the result has v of degree 1, so it is Z. From Y the leaf of v keeps the longest bracket and the last slot; take it off and v has
   degree 1 again; so the result is Y. So the first step either touches the other leg or is a pair. A single leaf on the short leg is followed by at most 2 more, a run of at most 3.
   In general: a run that begins with the leaving step has at most 3 leaves on a leg that was there before, because the first of them is not special.

With m₀ nodes on a leg at the start and Δ nodes given to the others: at most Δ + 1 runs of at most 3, and at most one node with each of the other steps, so m₀ + 4Δ + 3. ∎

*Check.* `run4.py`: to 11 nodes no line with v of degree 1 except Z. `closure.cpp`, every path tower to 60 nodes: 0 returns to an open line; the longest run seen after leaving is 2; no tower with b ≥ 8 and a ≥ 4b + 13.

## 3. Step (d), done again without `symb.cpp`

**What the pencil gives.** In the scale 0 to 1 the zigzag bracket of length t covers (1 − t)/2 to (1 + t)/2, so a gap at x lies under the brackets longer than |1 − 2x|. A new leaf at x, on a
tip at p, needs length |x − p| = |1 − 2x|. In a pair, the two lengths are |1 − 2x| and |1 − 2y| in either order. Solving these small equations gives every way out:

| from | one leaf | pair (zigzag tip, other leg) |
|---|---|---|
| Z (tips at 1/2 and 0) | on v at 1/3, exactly slot (r + 1)/3 | (1/6 or 5/6, 2/3), (3/10 or 7/10, 2/5), (1/2, 1/3) |
| Y (tips at 1/2 and 1) | on the short leg at 2/3, exactly slot (2r − 1)/3 | (1/6 or 5/6, 1/3), (3/10 or 7/10, 3/5), (1/2, 2/3), and pairs with a node beside slot 0, (1/2, 0) |

The single-leaf entries are exact. From Z on v at slot g ≤ r/2: 2g − 1 brackets pass over it, so g = r − (2g − 1), g = (r + 1)/3; to the right of the middle only g = r, which is Y. From Y: 3g = 2r − 1. Both need r ≡ 2 (mod 3).
The pair entries are what the scaled equations allow; bounded corrections decide which of them occur for a given r. The denominators 3, 6, 10 and 5 are why the pattern repeats mod 30.
**The pencil does not finish the job.** Each later step is again a short list of points, but when a new end falls on an old one the scaled picture cannot say who passes over whom, and it keeps branching
(`scaled.py`: still growing at 14 nodes). I have no drawing that shows "6" at a glance. It stays a computer-assisted step.

**What closes it, for every r.** The whole question is a formula about whole numbers with + , − and ≤ only. Let L be the zigzag with some nodes put in.
* Before slot g there are o = g − (new nodes before g) zigzag slots, and min(2o − 1, 2(R − o)) zigzag brackets pass over the gap. No division, no case list.
* Zigzag brackets are nested, and stay nested. So a gap is sorted iff each *new* bracket passes over it exactly when it is among the k longest. That is T2.
* Pairs: read T4 in old lengths. With k = number of new nodes a bracket passes over, the word must be 0…0, then blocks "1" and "20", then 2…2. Over the zigzag brackets alone k never goes down as the length goes up,
  so every block "20" contains a new bracket. There are at most 7 of these, so "every block is complete" is a finite condition.

So "some tower leaves at r and adds 7 or 8 nodes" is, for each order of step types, a formula with r and the slots as unknowns (`smt.py`), and this kind of formula can be decided exactly.
The solver z3 5.5 does so in about 4 seconds (`proof.py 2 11 8`): 46 formulas have no solution for any r ≥ 11 and close every order; 20 have one; none is undecided.
A chain that passes 6 nodes has a first moment with 7 or 8, so this is enough.

**These are all the orders that occur, for any r ≥ 11** (0 = leaf on the zigzag leg, 1 = leaf on the other leg, P = pair), the same from Z and from Y:
`1`, `P`, `P0`, `P01`, `P1`, `P1P`, `PP`, `PP1`, `PP10`, `PPP`.
So a tower that leaves at r ≥ 11 makes **at most 4 steps, the leaving one included**, and a single leaf as leaving step is always the last step. Six nodes come only from PP10 and PPP. (This is sharper than the write-up.)

**Checks on my own argument.**
* The formulas on plain numbers against `brute.cpp`, which tries every gap and compares lengths and uses no T1, T2 or T4: number of lines at every level equal, two legs r = 5 to 60 (up to 7 nodes), three legs r = 8 to 22 (up to 6 nodes). 0 differences.
* `brute.cpp` alone, r = 11 to 420, up to 9 nodes: never more than 6; 6 exactly at r = 16, 35, 46, 65, …, 395, 406 (r ≡ 5 or 16 mod 30, from 16 on). r = 3 to 10 as in the write-up's table. For r = 3 and 4 the count goes on to at least 12.
* A second solver, cvc5 1.5, on the same 66 formulas: the same answer on all 66 (one of them, Y followed by PPPP, only after splitting r into its four classes mod 4; `DUMP` writes the files, the split was done by hand).
* `symb.cpp`, rerun: none with 7 or more, and 11 + 70 + 41 + 66 + 43 + 20 = 251 families, as stated.

## 4. Is the case list of `symb.cpp` complete? Yes

Read after §3 was finished. R = zigzag slots, B = nodes added so far.
* **One leaf, length l.** T1: the old bracket of length l passes over the gap, the one of length l − 1 does not. If l is 1 or m, or one of the two is a new bracket, l is in the list `kn` (1, m, λ, λ + 1). Otherwise both are zigzag brackets, neighbours in length;
  they contain the same number a ≤ B of new nodes, so none of these lies between their ends. Put D = l − a. If R − D is even the gap is at the right ends and 2g = R + l + (2c − a); if odd, at the left ends and 2g = R − l + (a + 1 + 2c); here
  c ≤ B counts the new nodes before the gap. That is exactly the program's −B … 2B and 1 … 3B + 1. The spare leaves of v lie beyond both ends and change neither a nor c.
* **Pair, lengths L1 < L2.** The old brackets L1 and L1 − 1 differ on at least one of the two gaps, and so do L2 − 1 and L2 − 2 (T4: from L2 − 1 up all pass over both). Hence two equations, each naming one of the two gaps. All nine positions of the two old tips and both orders of length are tried.
* **Solving.** The determinants are 1, 3, 5 or 9 in absolute value, never 0 (the program stops if one were). All residues of k are tried when it divides, and the ranges it splits into cover the old one.
* **Rejections.** Every test in `check` is a consequence of T1 or T4; the full test of a line is used only when the range is a single r. Lines dropped as "again a zigzag" are only Z and Y at the first step, which is right by (a).
* **Repeats.** The key that merges lines contains r's class and range, all gaps, tips and brackets, so only equal states are merged.

## 5. From "no tower" to "no property": the argument in full

**Setting.** 𝒞 is any class of graceful lines, each with a tree T and a node v on slot 0. *𝒞 steps down* if every line of 𝒞, except those of finitely many base pairs (T, v), becomes a line of 𝒞 with the same v on slot 0 when some leaf other than v, or some two leaves other than v, are taken off.
What else 𝒞 asks for does not matter.

**Claim 1.** *Then some path with some inner node v has no line in 𝒞.* Let q be the largest number of edges of a leg in a base path. Take a path with legs 8 and a > max(q, 9) + 35, and suppose it has a line in 𝒞. Step down until a base pair is reached; this happens, since nodes are lost each time.
All lines on the way are lines of paths with v on slot 0. Let L be the base line. It may be *any* line of its path; that is allowed for here.
* L not open: by (a) no later line is open, and by (c) a ≤ q + 4·8 + 3. No.
* L open, so L is Z or Y by (b), and the tower never leaves: the short leg has at most 1 node, not 8.
* It leaves at r ≥ 11: at the leaving point one leg has at most 1 node, and at most 6 nodes come after, so the short leg has at most 7. No.
* It leaves at r ≤ 10: both legs have at most 9 nodes there, and by (c) as repaired a ≤ 9 + 4·8 + 3. No. ∎

For the star as only base case the same four lines give: legs a, b with b ≥ 8 and a ≥ 4b + 13 have no tower.

**The condition that was hidden.** On a path with 3 or more nodes the largest degree is 2, so *every* inner node is a node of largest degree. Claim 1 kills a property that promises a line for **every** v of largest degree, as PD does.
It says nothing against a property that promises a line for **some** v of largest degree, and that would be enough for the conjecture: with v next to an end of the path, Y is a tower for every size.

**Claim 2 (closes it).** *Some spider with legs a, 7, 1 has no line in 𝒞 either.* Its centre has degree 3 and is the only node of largest degree, so "some" and "every" agree. `proof.py 3 60 40 "7 1"`: for every r ≥ 60, no chain that leaves the open lines at r completes short legs 7 and 1
(351 formulas closed, 132 with a solution, 0 undecided). If it leaves at r ≤ 59, the long leg has at most 58 nodes and (c) gives a ≤ 58 + 4·8 + 3 = 93. If it never leaves, the short legs have at most 1 node each. If the base line is not open, a ≤ q + 35.
So a > max(q, 58) + 35 has no line in 𝒞. With legs 8 and 1 in place of 7 and 1 (own run, same counts; 58 + 4·9 + 3 = 97) no a ≥ 98 has a tower. ∎ This claim rests on `symb.cpp` and on my program, and mine was decided by one solver only.

So the statement of finding 2 should read: *no property that gives, for every tree, a line at every (or at some) node of largest degree can be carried by …*, with the paths for "every" and the spiders a, 7, 1 for "some".

**Other assumptions, all harmless.**
* v may lose its largest degree on the way down (a leg may vanish). The argument allows it. A class that insists on largest degree has fewer lines.
* Pairs need not be true pairs. Pairs are never two nodes of the same leg.
* The base pairs must be finitely many. A class with infinitely many base trees, for example all trees with a long bare leg, is not touched.
* The step must build a line of T out of a line of the smaller tree. An induction that proves T by any other route, for example by gluing, is not covered.

## 6. What is proved after this reading, and what is not ruled out

**No gap found by this referee** (status words are the author's to set, once both reports are in):
1. For every r ≥ 11, a leaf-or-pair tower on a path, v fixed on slot 0, that leaves the zigzag at r nodes adds at most 6 nodes, in at most 4 steps (the leaving one included).
2. A path with v inside, legs b ≥ 8 and a ≥ 4b + 13, has no leaf-or-pair tower; nor has v with legs a, 7, 1 (a ≥ 94) or a, 8, 1 (a ≥ 98).
3. No class of lines that serves every tree at every, or at some, node of largest degree steps down by leaves and pairs, v fixed on slot 0, to finitely many base pairs.

1 and 2 are computer-assisted with no size limit; they are not checked by hand.

**Not ruled out:**
* Steps that move v, or that take v off slot 0 on the way.
* Loop folds, and any step that touches a long leg away from its tip.
* Steps of three or more nodes, bounded or not. (a) and (d) are only about one or two. Even a fixed bound of 3 is open: the write-up has a failure at 42 nodes, not a proof for all sizes.
* Gluing, or any step that joins two lines.
* Infinitely many base trees, for example long bare legs handled by a separate theorem.
* PD and E themselves. They speak of one step, and nothing here is evidence against them.

## 7. Small points for the write-up

* Say "every node v of largest degree" in finding 2 and in §7, or name the spiders there.
* (c): add the two repairs of §2.
* (d): "at most 4 steps, the leaving one included" can be added, with the ten orders.
* The 6-node values r ≡ 5 or 16 (mod 30) are an **Observation** (r ≤ 420 here), except that a family r = 30k + 5 is claimed for all k by `symb.cpp`; I did not check that family separately.

## 8. Commands

```sh
cd tools/meet/referee/work_trap_B; pip install z3-solver cvc5
g++ -O3 -march=native -w -o /tmp/brute brute.cpp; g++ -O3 -march=native -w -o /tmp/closure closure.cpp
/tmp/brute 3 60 12; SHOW=1 /tmp/brute 35 35 8        # one r at a time; the lines themselves
for r in $(seq 11 420); do /tmp/brute $r $r 9; done  # 35 s of CPU
python3 testnum.py 2 5 60 7; python3 testnum.py 3 8 22 6   # formulas against brute force
mkdir -p /tmp/d2; DUMP=/tmp/d2 python3 proof.py 2 11 8     # step (d), every r >= 11
python3 second.py /tmp/d2 45000                            # the same formulas, second solver
python3 proof.py 3 60 40 "7 1"; python3 proof.py 3 60 40 "8 1"   # legs a,7,1 and a,8,1; 1 to 2 min each
/tmp/closure 60; python3 run4.py 11; python3 scaled.py 14
```
