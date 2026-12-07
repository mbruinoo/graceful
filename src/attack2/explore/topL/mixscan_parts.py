import sys
sys.dont_write_bytecode = True
def parts(N, k, lo):
    """nonincreasing k-tuples of integers >= lo with sum N"""
    if k == 0:
        if N == 0:
            yield ()
        return
    for first in range(N - lo * (k - 1), lo - 1, -1):
        for rest in parts(N - first, k - 1, lo):
            if not rest or rest[0] <= first:
                yield (first,) + rest
