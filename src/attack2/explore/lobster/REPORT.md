# Leafy lobsters and one two-pointer walk

Directory `src/attack2/explore/lobster/`. `run.sh` rebuilds every `.out`. Expectations were written
before each run and marked afterwards in `EXPECTED.txt`. Every walk reported as found was replayed
insertion by insertion on an explicit placement, with Lemma IC checked from scratch (`lob.replay`,
reusing `../walk/conv.py`), and the final tree was checked. Nothing is committed.

## Findings

1. **The walk becomes a word problem (Proved by the derivation in §1; to be refereed).** Take a seed
   that is a nested caterpillar placement and contains every non-leaf vertex. In the seed's own
   labels a two-pointer walk is a rook walk on (left receiver, right receiver):
   - feeding the right receiver moves the left one by ±1;
   - feeding the left receiver moves the right one by ±1;
   - every move is legal, by band2 PROOF Lemma 2.1 and §3.2, because the blocks never move.

   A monotone (staircase) walk is a word in two letters. Its lines must satisfy one condition:
   the v-blocks between consecutive h's match the column demands, and the h-blocks between
   consecutive v's match the row demands. Runs must have the right parity and be no larger than
   the demand. Excursions supply the even surplus.
2. **The staircase from the critical gap breaks** (`stair.out`). This is the exact search over hub
   leaf splits, block orders and both spine directions, with runs ≤ 2. It succeeds for 17–19 of 30
   lobsters at n = 30, 17–18 of 30 at n = 50 and 12–14 of 30 at n = 100.
   - At the critical gap the rows hold the arms of every other hub and the columns hold the rest.
     The staircase zips consecutive hubs together, so it needs their odd arms balanced.
   - It even fails on stars, where every arm is a column, so at most one arm can be odd. This
     explains why band2 puts its gap inside c's block.
   - The inward staircase from a gap inside h1's block (band2's shape) needs h1's block to be about
     as large as the rest of the skeleton. That is by the same counting; it was not run.

   Both monotone shapes therefore cover only regular or one-hub-dominated lobsters.
3. **Non-monotone walks reach much further** (Observation, random leafy lobsters).
   - With random leaf counts: 30 of 30 at n = 50 found a walk by random seeds and a budgeted search
     (`e3_50.out`), and 18 of 30 at n = 100 (`e3_100.out`). The misses at n = 100 are the search
     budget running out; it was not shown that no walk exists.
   - With leaf counts in {1, 2, 3}: 28 of 30 at n ≈ 50 (`e4_50.out`). The 2 misses have walks under
     the exhaustive search (`e4_hard.out`).
   - Every small staircase failure from item 2 (n ≤ 21) has a walk (`walkany.out`).
   - The walks that were found mix inward and outward moves, usually start inside a hub's block,
     and show no readable rule (`readwalk.out`).
4. **Fails: one caterpillar seed + one two-pointer walk (feeding only seed vertices).** The search
   was exhaustive over all seeds: every hub leaf split, block order and spine direction, the spine
   extended into an end arm, every gap, and pointers within 8 of the seed, with 0 budget timeouts
   (`e5_timeouts.out`). It found no walk for 4 trees, each with exactly one leaf on every non-leaf
   vertex (`e5_fail_all.txt`). Smallest recorded, n = 30: hubs h1–h4, each with 1 own leaf, carrying
   3, 1, 5 and 2 arms, each arm with 1 leaf.
   - Why: with every demand equal to 1, each line is fed once. The walk is then forced into a
     diagonal staircase, so rows and columns must balance in walk order, and the only slack is one
     zero line per hub.
   - Random search on this family found walks for 15 of 30 at n = 50 and 4 of 20 at n = 100.
   - Whether these trees are buildable at all (by several runs) was not checked. Conjecture L is
     only an Observation to n = 20.

## Ideas, status

- (1) Hand-over: build hub 1 as in band2, then continue the walk into the next hub. This breaks
  for the reason in item 2. Pointers sweep the seed lines in a fixed order, and the hubs alternate
  sides, so a hand-over needs parity balance between consecutive hubs. This was not rescued.
- (2) Caterpillar seed (spine + arms) + one long walk. It works at random leaf counts up to the
  search wall (n ≈ 50, most of n = 100). It **Fails** for coronas of lobster skeletons (item 4).
- (3) Next step suggested by item 4: let the walk feed a band point. A walk point would become an
  arm while the walk is running. The two-pointer lemma allows this, but the model here excluded
  it. Alternatively, allow a second walk. Either way the extra freedom is needed exactly when all
  demands are 1.

## Files

- `lob.py`: seeds, replay and the final check.
- `stair.py`: the staircase search (E1).
- `walkany.py`: exhaustive seed and walk search.
- `walkrand.py`: random seeds with a budgeted search.
- `readwalk.py`: prints the shape of found walks.
- `extend.py`: seeds whose spine runs into an end arm.
- `tocheck.py`: the timeout audit.
