"""Second, independent checker that replays the deal.
Input: m and legs as (inner label, outer label).  Each leg is turned into its
number sequence (a, b) with a = inner (first move up from the centre 0) and
b = |outer - inner|.  The deal is replayed: numbers m+N, m+N-1, ..., m+1 are
handed out one at a time; the number c must be the next unused number of exactly
one leg, and that leg's tip moves from its current label by c (up or down) to a
label that is new, and lies in [m+1, m+N]."""
def replay(m, legs):
    N = 2*len(legs)
    seqs = []
    for u, v in legs:
        seqs.append([(u, +1), (abs(v-u), +1 if v > u else -1)])
    owner = {}
    for i, s in enumerate(seqs):
        for j, (c, d) in enumerate(s):
            if c in owner: return f"number {c} used twice"
            owner[c] = (i, j)
    if sorted(owner) != list(range(m+1, m+N+1)): return "numbers are not m+1..m+N"
    tip = [0]*len(seqs); step = [0]*len(seqs); used = set()
    for c in range(m+N, m, -1):
        i, j = owner[c]
        if j != step[i]: return f"number {c} dealt out of order on leg {i}"
        c2, d = seqs[i][j]
        if j == 0 and d != +1: return "first move must go up"
        new = tip[i] + d*c
        if not (m+1 <= new <= m+N) or new in used: return f"label {new} bad"
        used.add(new); tip[i] = new; step[i] += 1
    return True
