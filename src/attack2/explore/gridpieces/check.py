"""Check a valid deal from the definition. A deal = list of legs, each leg = list of
labels from the centre outward (centre label 0 implicit)."""
def check_deal(legs, lens=None):
    N = sum(len(l) for l in legs)
    labs = [v for l in legs for v in l]
    if sorted(labs) != list(range(1, N+1)): return False, "labels"
    lengths = []
    for l in legs:
        prev = 0; last = None
        for v in l:
            d = abs(v - prev)
            if last is not None and not d < last: return False, "not decreasing"
            lengths.append(d); last = d; prev = v
    if sorted(lengths) != list(range(1, N+1)): return False, "lengths"
    if lens is not None and sorted(map(len, legs)) != sorted(lens): return False, "shape"
    return True, "ok"

def parse(line):
    parts = line.split('|')[1:]
    return [list(map(int, p.split())) for p in parts]

if __name__ == "__main__":
    import sys
    for line in sys.stdin:
        if "FOUND" in line:
            print(check_deal(parse(line)))
