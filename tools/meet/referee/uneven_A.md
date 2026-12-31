# Referee A on [UNEVEN](../../../src/blurred/UNEVEN.md) (31 Dec 2026)

**Verdict: stands, with small repairs. No gap found, so none is fatal.** The five points of section 9 were attacked in the brief's order. I did not re-prove the quoted tools (filling, order, signs, choice per item); I read their statements in below_half_B and even_branches_B.

## The five points

**2. Statement (5): holds.** Boxes that are not wholly before kid r but reach into z_1..z_r (straddling or going round) weigh at most K·2^k. A class that occurs has leaves/kids between 2^(k−1) and 2^k in every stretch, so K·2^k leaves is O(1) kids' worth. Kids between positions u and u+Δ number Δ·f/l up to Kρ, so the error stays Kρ *kids* for every 2^k. Stretch boundaries are fixed, so nothing accumulates. It needs x_b(f_k) ≥ Kρ: M/L is of order D·d ~ log³ against ρ ~ log², so it holds if the constant in M is chosen after the one in ρ.

**1. Powers in M: hold.** Lemma 1: the determinant count gives at most N/4 + d removals. Order and signs give (2); the operator bound is d times the largest entry, so K·D·L·d. In Lemma 2, |r| ≤ K·D·√(L·d) and |η| ≤ K·D·L·√d/M ≤ ¼; the error in x_b(a) is at most K·D·L·√d·ā. M = K·D·L·d is enough (√d to spare). Entries of (uuᵀ−1)/L reach 1+1/L, which is harmless.

**3. Slots at moved kids: the conclusion holds, the wording has a hole** (repair 1).

**4. Stretch B and W, small classes: hold.** W has no border kids, so every match is between two different positions, however short the lines. With fewer than Kρ kids, (5) is trivial. With more, the excess lone boxes hold at most Kρ·2^k leaves, which is Kρ kids.

**5. U with several contacts: holds.** Counting edges in the forest of U-nodes and contracted components, contacts beyond one per component number at most |U|−1. Each is given up at cost 1.

## Cases no one named (argument, and the program where it says "run")

| case | what happens |
|---|---|
| star (run) | hubs without children, all equal; error 0 |
| path of 7 (run) | all hubs in W; error 3 |
| equal hubs, rank 1 (run; Lemma 1 also) | nothing removed; θ = ½ |
| all hubs in W (run) | lone stretches only; fine |
| one hub with nearly everything below it (run) | Lemma 1 takes it out of every family it could spoil; it ends in a later family or W; nothing breaks |
| a kid with nearly all leaves (run) | its hub goes the same way. In W the kid sits near time 0 and its leaves spread over [T, n′]: a lone stretch to the global end, as needed |

## Small repairs

1. **Section 5, "Kid edges".** A kid whose hub is *not* in G_B but which is finally placed in stretch B is covered by neither bullet as written. At the low end the slot formula also changes at G_B (opposite end to same end), so "neither do their slots" does not carry across. One sentence does all cases: its time moves by at most Kρ kids' worth from its own draft, so its slot moves by half that; draft slots have bounded density, so each prefix count changes by at most Kρ.
2. **Section 4, W.** Say that lines may be shorter than 2^k, or one empty, and that this is harmless with no border kids.
3. **(3).** State the order of the constants (M's after ρ's).
4. **Optional simplification.** x_b is a signed sum of whole group totals, so every Λ_b is a whole number, and at one of the two ends it is exactly a boundary between kids (that end's kids before τ_b are all the kids of whole groups). So two border kids never sit at the same position, and the shift by 2^k is not needed. In one 700-hub run, 0 of 40 stretch starts had border kids at both ends.

## Own program

[`work_uneven/`](work_uneven/): `lemma1.py`; `build.py` (the whole numbering from the text, error counted from the edges); `t1.py`–`t3.py`, `run.py`.

* **Lemma 1:** 20 very uneven, equal or one-huge-hub families, no failure. Controls: with nothing removed the bound L/10 is broken 20/20; with L/10000 the removal count is broken 20/20.
* **Lemma 2 and the matching:** identity to about 1e−11, every box of positive length, leaf amounts per kid right, every number used once. Error 79 to 224 for n from 29,000 to 3.4 million, and it follows the group size rather than n. The kid-count deviation in (5) stays about 4 to 7 up to class 9 (14.5 with one hub of 8,000 kids in W).
* **Controls that bite:** all shares ½: (5) deviation 4.7 → 20. Hubs sorted by size instead of ordered: error 79 → 316, shares far outside [0,1].
* **Controls that did not:** no shift (see repair 4), border kids left at their draft, no filling. The error is then dominated by the group size, so these runs do not test those steps; they rest on reading.
* **Limits:** greedy order and signs, random drafts in place of the choice lemma, group sizes far below the proof's. θ leaves [0,1] in several runs for that reason (the identity still holds).
