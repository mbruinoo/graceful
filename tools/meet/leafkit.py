#!/usr/bin/env python3
"""Tree meet, leaf round: the kit. One file, no dependencies.

A tree sits on a line, one dot per slot, FINISHED: every edge has a different number (the
distance between its two ends). Now one new dot is hung off an existing dot and put in a new
slot at the end of the line. Usually that breaks it: the new edge repeats a number.
Your rule repairs the line. One MOVE swaps two dots. The score is how many moves you need.

Your entry is a file rule.py with one function:

    def move(edges, slot, look):   # edges: list of (a, b); slot[d] = slot of dot d
        return (d1, d2)            # the two dots to swap next

look(d1, d2) tells you how many repeated edge numbers there would be after swapping d1 and d2.
You get LOOKS looks per move; one more raises an error and the game is abandoned. Reading the
current line and its edge numbers is free and unlimited. Working out for yourself what a swap
WOULD do, without look(), is outside the rules: looks are the thing being rationed.
A game is abandoned after CAP moves and then scores CAP. The new dot is the highest-numbered one.

  python3 leafkit.py run rule.py             practice: sizes 12 16 24 40 80 150, leaf on 5 different dots each
  python3 leafkit.py run rule.py 80 3        size 80, practice set 3
  python3 leafkit.py show rule.py 40 17      every move of one game: size 40, leaf hung on dot 17
"""
import importlib.util, random, sys
LOOKS, CAP = 100, 200
SEED = {12: 12, 16: 13, 24: 14, 40: 15, 80: 16, 150: 17}
LINE = {
 12: "2 11 0 7 5 1 8 10 4 6 3 9",
 16: "8 1 14 0 5 13 3 12 15 11 9 10 7 2 4 6",
 24: "19 5 17 22 7 4 20 1 23 14 21 6 16 11 10 15 3 0 12 13 9 2 18 8",
 40: "39 6 2 15 10 30 37 0 1 29 12 38 27 13 26 31 32 35 25 9 22 28 5 3 34 36 17 18 7 8 19 14 11 16 23 20 4 24 33 21",
 80: "0 79 2 12 72 71 7 32 73 15 14 48 21 40 78 1 38 43 30 77 76 11 16 8 74 18 51 20 59 13 75 33 62 29 60 53 58 35 37 39 68 44 36 19 69 31 63 17 4 57 3 65 41 34 27 55 67 52 6 9 24 46 25 54 22 26 42 10 45 64 23 61 47 50 49 28 66 70 56 5",
 150: "28 67 118 43 31 125 1 117 122 143 141 105 149 76 139 110 59 0 112 146 30 101 144 148 128 147 133 2 121 132 5 98 6 79 4 137 24 90 126 40 8 3 53 44 29 142 55 134 56 120 16 66 20 94 7 63 78 64 136 18 65 9 23 107 72 62 25 60 17 11 45 19 80 81 115 130 96 140 102 114 10 70 35 89 99 50 34 97 69 113 119 21 61 138 84 82 52 73 27 68 49 127 93 12 95 103 87 88 71 92 13 33 77 75 14 51 109 46 111 86 106 124 145 47 91 100 83 54 129 42 37 131 38 41 48 32 135 39 74 104 26 85 108 116 15 123 58 36 22 57",
}
def start(n, v):
    r = random.Random(SEED[n]); E = [(r.randrange(i), i) for i in range(1, n)]
    return E + [(v, n)], [int(x) for x in LINE[n].split()] + [n]
def repeats(E, s): return len(E) - len({abs(s[a] - s[b]) for a, b in E})
def play(path, n, v, show=False):
    spec = importlib.util.spec_from_file_location("rule_%d_%d" % (n, v), path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)   # fresh notes per game
    E, s = start(n, v); random.seed(v); left = [0]
    def look(a, b):
        if left[0] == 0: raise RuntimeError("out of looks")
        left[0] -= 1; t = list(s); t[a], t[b] = t[b], t[a]; return repeats(E, t)
    for k in range(CAP + 1):
        if repeats(E, s) == 0: return k, "finished"
        if k == CAP: break
        left[0] = LOOKS
        try: a, b = m.move(list(E), list(s), look)
        except RuntimeError: return CAP, "out of looks on move %d" % (k + 1)
        if a == b or a not in range(n + 1) or b not in range(n + 1): return CAP, "bad move"
        s[a], s[b] = s[b], s[a]
        if show: print("move %d: swap dots %d and %d, now %d repeated" % (k + 1, a, b, repeats(E, s)))
    return CAP, "abandoned at the cap"
def leaves(n, setno): return random.Random(n * 100 + setno).sample(range(n), 5)
def main(a):
    if len(a) not in (2, 4) or a[0] not in ("run", "show"): print(__doc__); return
    if a[0] == "show": print(play(a[1], int(a[2]), int(a[3]), True)); return
    sizes = [int(a[2])] if len(a) == 4 else sorted(LINE); setno = int(a[3]) if len(a) == 4 else 1
    tot = 0
    for n in sizes:
        res = [play(a[1], n, v)[0] for v in leaves(n, setno)]; tot += sum(res)
        print("%3d dots + 1 leaf: moves %s" % (n, " ".join(str(x) for x in res)))
    print("total %d moves (set %d); an abandoned game counts %d" % (tot, setno, CAP))
if __name__ == "__main__": main(sys.argv[1:])
