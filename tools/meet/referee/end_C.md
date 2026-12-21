# Referee end_C: the two-end form of the fixed-end lemma

**Result.** Every buildable line, in each of the classes T, N, B, A, can be built from the bracket joining its two end dots,
with all later dots going strictly inside that bracket. Verdict: **NO GAP FOUND**. Two steps left unsaid in
[end_B.md §2](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/end_B.md) are
supplied below (a companion leaf arriving with the later end; the top bracket of a halfway line). This is the second reading
that report asked for; its author was the first.

Code: [`work_endC/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_endC),
written without using `work_endB/` or `src/whyend/`. I had read end_B's report and its program before writing mine, so the
code is separate but the reading was not blind.

## 1. The claim, restated

A *line* is a graceful line of a tree. Classes as in `classify` and `classOK` of
[`eg.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/endgame/eg.cpp): every single leaf
insert between graceful lines is allowed in all four. A pair of leaves on old dots, between graceful lines, is allowed

* in T never; in A always;
* in B when, for some order, the halfway line has lengths 1..m with exactly one doubled and one missing (m = dots before the pair);
* in N when moreover missing = doubled + 1, the first leaf has the doubled length and the second ends with doubled + 2.

**Claim.** Let X be T, N, B or A, and let L, with end dots u and v, have a chain in X. Then u and v are joined in the tree, and
L has a chain in X that starts at the edge uv and has u and v on its two ends on every line. This includes the halfway lines of its pairs.

## 2. The argument, checked step by step

**Step 0: dots are never uncovered.** Inserts only push dots inwards. So an end dot of L has been on its end since it was placed.

**Step 1: u and v do not arrive in the same pair.** The longest bracket of L' + pair would join two new dots, but both hang on old ones.
If both are on the start edge there is nothing to do. Otherwise call the later one v. Let L' be the line just before v arrives. It
has at least 2 dots, and u is on an end of it.

**Step 2: v may be taken alone.** Say v arrives with w. (*Not said in the argument for the stronger form; it is said for the lemma.*)

* v hangs on u by the longest bracket. So L' + v has the lengths of L' plus one new longest: graceful.
* L' + v to L' + v + w is then a single insert between graceful lines, legal in every class.
* w is not on an end, since u and v hold both.

This happens only in class A (Step 4). In N and B no pair is ever split.

**Step 3: raise the chain of L'.** The twice refereed lemma gives a chain in X to L' that starts at an edge ux and keeps u on its end.
Hang v on u outside every line of it. The first line becomes u x v, reached from the edge uv by a single insert. Every later insert
is on the far side of u, so it lies under v's bracket. v's bracket is therefore always the longest, and no other length changes.

| class | why the raised move stays in the class |
|---|---|
| T | graceful to graceful by one leaf |
| N | the halfway line gains one length, m + 1, once. Doubled, missing, first leaf's length and second leaf's length are the same numbers, so the test gives the same answer |
| B | same, with only doubled and missing to compare |
| A | graceful to graceful by two leaves; both still hang on old dots, and neither hangs on v |

**Step 4: halfway lines, which are not graceful.** "The two ends are joined" is not automatic there: if the missing length were
the top one, m, no bracket would join the ends. *It cannot happen in a B or N move.* Suppose the halfway line has no bracket of length
m. Its old brackets have length at most m − 1. The second leaf stretches each by at most 1, so length m + 1 of the full line must be
the second leaf's own. That leaf is then on an end, and no bracket passes over an end slot. Removing it changes nothing else and
leaves 1..m: graceful, not one-band. The top length is not doubled either, since it fits in one place only.

The same reasoning shows that no B or N pair makes a new end: remove the new end dot and a graceful line is left; remove the
other one and the lengths of L' plus one new longest are left, also graceful.

The argument does not in fact *need* the ends of a halfway line of L' to be joined. In the raised chain they are joined by v's bracket.

**Step 5: from v onwards.** The raised chain ends at L' + v. Then comes w if there was one, then the old moves unchanged. By Step 0 none
of them covers u or v. ∎

**Points pressed on.**

| worry | answer |
|---|---|
| end dots of L that became ends at different times | this is the general case. Whatever covered the far end before v belongs to the chain of L', and the lemma replaces that chain |
| u itself arrived late, or in a pair | hidden inside the lemma, which returns a chain starting at an edge with u |
| the lemma's chain has the wrong far end | harmless: v covers whatever is there |
| `eg.cpp` keeps splittable pairs in A, `lines.cpp` drops them | the buildable lines are the same, and Step 3 works for both |

**A little more is true.** The new chain is the old one with its dots reordered. In N and B it uses exactly the same pairs, so
bounds such as "at most two near-misses" carry over. The last move is unchanged, unless it placed u or v or was the start edge. As
end_B says, side rules on the lines in between, such as rule M, do **not** carry over.

## 3. Computer checks

| check | bound | result |
|---|---|---|
| Buildable = buildable from the end-to-end edge with no insert at an end slot; classes T, N, B, A | all trees on n ≤ 13 | 0 differences |
| Every tree is present in that list (1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551 trees on 2 to 12 dots) | n ≤ 12 | all present |
| B or N pair whose halfway line lacks its top bracket or has it twice; B or N pair with a new end | 3,804,880 class B pairs, lines on n ≤ 13 | 0 and 0 |
| Move that changes class when v is hung outside | every move keeping slot 0, onto n ≤ 13 dots | 0 |
| The argument run as a procedure on random chains; every new move checked by the definition, both ends checked on every line and halfway line | 2,800 chains, up to 26 dots, 22,902 moves; 1,737 class A pairs with a new end | 0 illegal, 0 ends lost |

Lines at 13 dots, both mirror images counted: T 69,270, N 522,952, B 2,014,184, A 2,504,156. The counts at 12 agree with end_B's.
The list is made forwards, trying every slot and parent and testing only lengths, so it does not use the sorted-gap rule.

```sh
cd tools/meet/referee/work_endC
g++ -O2 -march=native -o /tmp/te twoend.cpp && /tmp/te 13      # 21 s
python3 replay.py 14 300 1; python3 replay.py 26 400 7         # 3 s and 20 s
```

## 4. One consequence

A build is insert-only inside one fixed outer bracket uv, so the buildable lines of T split into disjoint classes, one per edge uv, and
each can be counted (or searched) with the two outer gaps closed. For LAST(2) in
[the write-up §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/whyend/WRITEUP.md), if y is a leaf of v
it can go on last as the outer end, so the claim there is just that T − y has a buildable line with v on an end; for any other y,
the last move may be taken strictly inside a bracket from v to one of its neighbours. This narrows the unproved step
to interior gaps but does not prove it.
