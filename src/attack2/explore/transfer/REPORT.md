<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Transfer labellings and buildability: report

**Bottom line:** every transfer labelling I built for diameter 4 and diameter 5 was buildable. But a transfer of a pair of leaves does not keep a placement buildable in general, and no simple local condition X fixes that. What makes it work seems to be the global layout of the alternating chain, and I did not find the full reason.

Everything is in `/home/user/graceful/src/attack2/explore/transfer/`. `EXPECTED.txt` has the expectation written before each run, with its result. `run.sh` rebuilds all outputs. `peel.cpp` is the buildability test (greedy leaf removal); it agreed with brute force on 400 placements. Greedy is an exact test because of the diamond lemma (README §15, already Proved), and `safe.py` re-checks that for m ≤ 10. Nothing was committed. You asked for a REPORT file, but my tools refused to let me write one, so this message is the report.

### Findings

1. **Diameter 4 is always buildable in the sample** (*Observation*).
   - I implemented the transfer chain: star with centre 0, then 0 → n → 1 → n−1 → …, each step keeping a set that is symmetric for the next transfer (Hrnčiar–Haviar order: odd arms, then even arms, then centre leaves).
   - Even centre degree is handled by the caterpillar graft, done as end insertions. That step keeps buildability by Theorem G.
   - Sample: 900 random trees with 100–305 vertices (`d4_mix.out`, `d4_small.out`, `d4_big.out`), about half with even centre degree. All 900 were buildable, and every one was settled by the first random greedy run.
   - The same held for 1300 chains with random kept pairs and random arm orders, 6–171 vertices (`d4rand.py`). So it is not tied to H–H's particular choices.

2. **Every intermediate step of the chain is buildable** (*Observation*). I moved the pool one pair at a time in random order: 23066 of 23066 intermediate placements were buildable (`inter.out`). So inside this chain, each single transfer keeps buildability.

3. **Diameter 5 is always buildable in the sample** (*Observation*).
   - My reconstruction from Superdock's sketch: take a diameter-4 chain labelling with u at 0 and add v = n+1 on u. Then move v's branches over in consecutive pairs (S_{2j−1}, S_{2j}), whose labels sum to n+1 = f(u)+f(v).
   - The other parity cases: remove one star branch, then graft it back at u, or at v by taking the complement first (Theorem G).
   - Result: 100 of 100 random trees with 40–97 vertices were buildable, covering all four parity classes (`d5_mid.out`).
   - My generator often finds no chain (1665 failed draws), so only the trees it could label are counted.
   - The 100–200 vertex run did not finish within 15 minutes, so I dropped it. Diameter 5 is untested at the requested large sizes.

4. **Moving a single removable leaf keeps the core** (*Proved*, short, needs refereeing).
   - Statement: if x is a removable leaf of u and 2x = f(u)+f(v), then moving x to v gives a placement with the same core. In particular it keeps buildability, in both directions.
   - Proof: by Lemma IC, x's gap has exactly two receivers, and 2x = u+v says v is the other one. So removing x from either placement gives the same P−x. By the diamond lemma, the two cores are equal. ∎
   - More generally, if the moved set can be removed by removal steps both before and after the transfer, the cores agree. But that condition holds in only 390 of 4014 chain sub-steps, so it is not why the chain works.

5. **A general pair-transfer lemma "under condition X"** (*Fails* for every X I tried).
   - On buildable placements, pair transfers often break buildability: 922 of 2798 at m = 8 (`tstep8.out`).
   - "Both moved leaves are removable" still fails. Smallest case, m = 7: `0-7 1-7 2-7 3-4 3-6 3-7 5-7`, moving 2 and 5 from 7 to 0.
   - The chain always satisfies a nesting property I'll call NEST (`classes.py`): every other arm leaf lies between the two moved leaves exactly when its length lies strictly between their two lengths.
   - Even in band placements (centre at 0, its neighbours in a bottom and a top block, as in README "Bands"), NEST does not suffice. Smallest failure, m = 9: `0-1 0-6 0-7 0-8 0-9 1-3 1-4 2-7 5-9`, moving 3 and 4 from 1 to 6. Leaves 3 and 5 then each have to be removed before the other, so neither ever goes (`cond_band.out`).
   - Adding "every other arm carrying leaves lies outside [u,v]" still fails on the same example.
   - What that example lacks is the chain's order: arms used from the outermost inwards, with leafless centre neighbours innermost.

6. **Why it works: not found.**
   - The removal order is not simply by chain position; the forced orders go both ways (`orient.py`).
   - Most promising route: every chain placement is a band placement. `arms/PROOF.txt` §1 gives a sufficient criterion for buildability there: (i) bottom-arm leaf lengths increase left to right, (ii) top-arm leaf lengths decrease, (iii) the "must go before" sets form a chain.
   - Next step: prove that a chain step keeps (i)–(iii). NEST supplies the local part of (i)/(ii) for the moved pair.
   - That would give a theorem: every alternating-chain transfer labelling of a diameter-4 tree is buildable, with the centre at 0 when the centre degree is odd.

### Could not reconstruct from the literature
- **Banana and generalized banana trees with h ≥ 1** (Hrnčiar–Monoszová; Sethuraman–Jesintha). Superdock (arXiv:1403.1564 §2.7) gives only the label pattern of the auxiliary tree S′ and the order v1 → … → vm, which was not enough to rebuild it. Nothing was tested, so goal (3) is open.
- **The original H–H diameter-5 case analysis.** Mine is a reconstruction plus Theorem G grafts, not their construction.
- **H–H's exact choice of which pairs to keep.** All the choices I tried were buildable.

I used only the copies of Superdock already in the scratchpad; no new web requests.
