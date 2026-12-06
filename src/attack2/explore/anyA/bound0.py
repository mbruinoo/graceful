# bound0.py -- q-dependent refinement of the hole bound for n_o = 0 (ups on the largest hubs); exploratory.
# Holes: the J-1 cells of [1,W] (W=(a+1)J-1) not used by path bottoms; their sum is (a+1)J(J-1)/2.
# Ups: cells [W+1,(a+q)J], all above every hub.  sum|f-h| >= sum_up f - sum_holes f + q*sum h - 2*sum_up h_f,
# with sum h = aJ^2 and sum_up h_f <= q*(largest admissible hubs) (hubs distinct, mean aJ, in [(a-1)J+1, W]).
import sys
def maxhubsum(a, J, cnt):
    # largest sum of cnt of J distinct hubs in [(a-1)J+1, W] with total aJ^2: take top cnt values, but
    # the remaining J-cnt must fit: their sum >= smallest possible. Greedy upper bound.
    W = (a + 1) * J - 1; lo = (a - 1) * J + 1
    top = sum(W - i for i in range(cnt))
    rest_min = sum(lo + i for i in range(J - cnt))
    return min(top, a * J * J - rest_min)
def feasible(a, q, J):
    W = (a + 1) * J - 1; B = (a + q) * J
    up = list(range(W + 1, B + 1)); Nup = len(up)
    holes = (a + 1) * J * (J - 1) // 2
    # ups use at most q per hub: distribute -> full hubs
    full, rem = divmod(Nup, q)
    best = q * maxhubsum(a, J, full) + (rem and rem * (W - full)) if full <= J else None
    if full > J: return False
    lb = sum(up) - holes + q * a * J * J - 2 * best
    return lb <= q * J * (q * J + 1) // 2
for J in [5, 7, 9, 15, 31, 101]:
    print(J, [(2 * a, next(q for q in range(1, 50) if feasible(a, q, J))) for a in range(1, 13)])
