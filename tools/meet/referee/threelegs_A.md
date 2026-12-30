# Referee A on THREELEGS.md (30 Dec 2026)

**Verdict: the mathematics stands, with small repairs. The prior-work paragraph does not stand: the six-leg theorem is already public.**
I found no false statement in claims 1 or 2 and no missing case. The first gap is in the text's account of what was known.

Page refereed: [`THREELEGS.md`](../../../src/largetrees/THREELEGS.md). My programs: [`work_threelegs/`](work_threelegs),
`sh run.sh` (Python 3 and g++ only, at most 4 threads, a few minutes); last output in `run.log`.

## The first gap: prior work

[Sato, "Rooted three-arm α-labelings and graceful six- and seven-arm spiders"](https://zenodo.org/records/24315259), dated 18 Nov 2026,
and the [repository stksk310/graceful-spider](https://github.com/stksk310/graceful-spider)
([v1.0.0 record](https://zenodo.org/records/25272646), 16 Dec 2026; six to eleven legs, Lean 4) already have:

* every three-arm spider outside a set E has an α-labelling with 0 on the centre (statement S6.1);
* E is **the same twelve triples**;
* every six-leg spider is graceful, by the same split into an α half and a half with 0 on the centre, with **the same 18** leftovers.

So claim 2 is not new, and the positive half of claim 1 is not new. The proofs differ (Sato: seed families and a Lean-checked
finite splitting; here: stacked blocks and polyhedra). "Each of the twelve has no such labelling" is checked here and here by me; the
parts of Sato's proof book I read say they do not use or assume it.
Our own [survey of 26 Dec](../../../notes/public_work_survey_26dec.md) already listed both records (table of spider results), so "one web
search found nothing further" is wrong.

| Source | How far read |
|---|---|
| Zenodo 24315259 and 25272646 | abstract (record description and date) |
| stksk310 README | read |
| its six- and seven-leg proof book (Japanese) | sections F6 and S0 to S2 read; the rest not. Lean files not checked, nothing run |
| its 8 to 10 leg preprint | unread |
| [arXiv:2607.12597](https://arxiv.org/abs/2607.12597) (six legs conditionally, Prop. 3.8) | fetched summary only |
| Huang, Kotzig, Rosa: every three-leg spider but (2,2,2) has an α-labelling, centre not fixed | search snippet only |

The search took about 15 minutes. I did not establish who else has six legs.

## What was checked, and held

**Coverage (a proof, not sampling).** I read the certificate files as data and derived the inequalities with my own code before opening
the writer's programs. Coverage is decided by my own exact integer test (Omega test plus region subtraction; agrees with brute force on
3,000 systems). No z3.

* a ≥ 18: covered except the line a = b = c even, and one point on it.
* a = 1 to 17: covered except finitely many single triples and the families (2,2,c).
* Equal even legs, a ≥ 28: covered, using the writer's two arrangements with cut points I found myself (affine in a, period 8 in a).
* (2,2,c): c = 15 + 2n and c = 20 + 2n, all n ≥ 0, checked symbolically; the smaller c are single triples.
* All 52 single triples left: a labelling built and verified, or none by exhaustive search. Without: exactly the twelve.

**Constructions.** Own constructor and checker (graceful, α, centre 0, from the definition). Every certificate sample builds (1,277).
Whole labellings on random and boundary triples inside the polyhedra (up to 651 nodes, over 1,300 triples in all), no polyhedron
lacked cut points where tried.

**The twelve.** Exhaustive search of α-labellings with 0 on the centre: none for each. All 274 triples with n ≤ 22: the ones without are
exactly these twelve.

**The 18.** Recomputed: the six-leg multisets with every triple among the twelve number 18, longest leg 6 (finiteness is clear, as a leg
of 7 or more gives a triple outside). Each has a graceful labelling with 0 on the centre, recounted.

**Gluing.** Hypotheses: α-labelling of one spider with the centre on the boundary label (complementing each colour class moves it from
0 to there), graceful labelling of the other with 0 on the centre. 1,704 joined spiders verified, including each of the twelve as second half.

**[`twelve.py`](../../../src/largetrees/twelve.py).** Its twelve labellings recounted from the definition with my checker: all graceful with 0
on the centre; same list. **The six-leg argument goes through without Panpa and others:** the second half is either outside the twelve
(its α-labelling is graceful with 0 on the centre) or one of the twelve (`twelve.py`).

**Controls that fail.** Second half shifted by one: rejected 50 of 50. Two labels swapped: rejected. Certificates removed (class (1,0,1)):
gaps appear (83 points and 17 infinite pieces without the certificates that cut a leg). In class (0,0,1) the same removals leave no gap,
so there is slack there.

## Repairs asked for

1. Replace the prior-work paragraph: credit Sato for claims 1 (positive half) and 2, with the dates above; drop "found nothing further".
2. The method text describes only the "dark shadow" elimination. [`check.py`](../../../src/largetrees/check.py) also uses a second kind of
   polyhedron (`witness` in `cegar.py`: cut points affine in the leg lengths, nothing eliminated). Say so. It is sound, and in my
   version the dark shadow alone left infinite gaps that these closed.
3. Claim 2 still rests its second half on Panpa and others in the main sentence; use the added note's argument there instead.

## Limits of this report

* The writer's `check.py`, `equal.py`, `family22.py`, `points.py` were read, not run (z3 is not installed here). I did run `twelve.py`.
* `cover.py:eliminate`, `witness` and the path-exception alternatives were read and are sound as far as I can see.
* My coverage proof is machine-only, like the writer's; it reuses the writer's arrangements (not the writer's inequalities).
