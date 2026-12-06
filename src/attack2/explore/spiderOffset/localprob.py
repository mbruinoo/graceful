"""Local cluster problem of the all-high ternary construction.
Given parent offsets (distinct ints), find child offsets E_(1)<...<E_(s), a parent assignment pi (rank j child
gets parent pi(j)) and a matching sigma in S_s with  E_(j) - pi(j) + 2 E_(sigma(j)) - sigma(j) = -K  for all j.
Report which residues K mod 3 are achievable."""
import itertools, sys
def solve(parents, W=6):
    s = len(parents); found = {}
    for E in itertools.combinations(range(-W, W + 1), s):
        for pi in itertools.permutations(parents):
            for sg in itertools.permutations(range(s)):
                vals = set(E[j] - pi[j] + 2 * E[sg[j]] - (sg[j] + 1) for j in range(s))
                if len(vals) == 1:
                    K = -vals.pop()
                    if K % 3 not in found: found[K % 3] = (E, pi, sg, K)
        if len(found) == 3: break
    return found
if __name__ == "__main__":
    for s in range(1, 5):
        for par in [tuple(range(s))]:
            f = solve(par)
            print("parents", par, "residues", sorted(f), {k: v for k, v in sorted(f.items())})
