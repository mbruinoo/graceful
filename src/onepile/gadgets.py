"""Check the three short paths of notes/one_pile.md section 4 on random integers.
A path starts at a node numbered p; 'nums' are the numbers of its new nodes."""
import random


def lengths(p, nums):
    return [abs(b - a) for a, b in zip([p] + nums, nums)]


def closure(p, H, t, e, rng):
    """6 edges.  H is a length already used and waiting for a node; t is a node number waiting for
    an edge.  The six lengths are the five other new numbers and t."""
    if p >= 3 * e:
        lo, hi = max(e, H - t - p + 2 * e), H - t - e
        u = rng.randrange(lo, hi + 1); u += (p + H + t + u) % 2
        return [(p - H + t + u) // 2, (p + H - t - u) // 2, H - t - u, H - u, H, u]
    u = rng.randrange(e, H - p - t - 2 * e); u += (p + H + t + u) % 2
    return [(p + H + t + u) // 2, H, (H - p - t - u) // 2, (H - p + t - u) // 2, (H - p + t + u) // 2, u]


def split7(p, H, w):
    """7 edges.  w small and free, p = w mod 2.  Places H; leaves two long lengths H-w, H-2w without
    a node and the number 2w without an edge."""
    return [w, H, 2 * w, p - w, (p - w) // 2, (p - 3 * w) // 2, p - 3 * w]


if __name__ == "__main__":
    rng = random.Random(2)
    A = 10 ** 6; e = A // 100
    done = clash = 0
    for _ in range(200000):
        p = rng.randrange(e, A); H = rng.randrange(8 * A // 10, A); t = rng.randrange(e, 15 * A // 100)
        a = closure(p, H, t, e, rng)
        if len(set(a)) != 6:
            clash += 1; continue
        want = sorted([x for x in a if x != H] + [t]) 
        got = sorted(lengths(p, a))
        assert H in a and got == want, (p, H, t, a, got)
        assert min(a) >= e - 1 and max(a) <= A, (p, H, t, a)
        done += 1
    print(f"closure (6 edges): {done} random cases hold, {clash} skipped for two equal numbers")
    done = clash = 0
    for _ in range(200000):
        H = rng.randrange(8 * A // 10, A); w = rng.randrange(e, 2 * e)
        p = rng.randrange(3 * w + 2 * e, A); p += (p - w) % 2
        a = split7(p, H, w)
        if len(set(a)) != 7:
            clash += 1; continue
        paid = [x for x in a if x not in (H, 2 * w)]
        assert sorted(lengths(p, a)) == sorted(paid + [H - w, H - 2 * w]), (p, H, w, a)
        assert min(a) >= e and max(a) <= A, (p, H, w, a)
        done += 1
    print(f"split (7 edges): {done} random cases hold, {clash} skipped for two equal numbers")
