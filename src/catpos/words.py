"""words.py KIND N COUNT SEED : KIND = "a,b,beta" (class of section 3) or "rand" (each spine node with a leaf with probability 1/2) or "p0.2" (probability 0.2)"""
import sys, random
k, N, C, sd = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); R = random.Random(sd)
def cls(a, b, be):
    """random word of the class, by random steps with backing up at dead ends"""
    st = [("", 0, 0, 0, 0, 0, None)]  # word, nodes, run, count, min, max, letters still to try
    while st:
        w, n, r, c, mn, mx, todo = st.pop()
        if n == N: return w
        if todo is None: todo = ["0", "1"]; R.shuffle(todo)
        while todo:
            ch = todo.pop(); rr = r + 1 if w and w[-1] == ch else 1; cc = c + ((-1 if len(w) & 1 else 1) if ch == "0" else 0); m1, m2 = min(mn, cc), max(mx, cc)
            if rr <= (a if ch == "0" else b) and m2 - m1 <= be and n + 1 + int(ch) <= N:
                st.append((w, n, r, c, mn, mx, todo)); st.append((w + ch, n + 1 + int(ch), rr, cc, m1, m2, None)); break
def rnd(p):
    while True:
        w = ""; n = 0
        while n < N: ch = "1" if R.random() < p else "0"; w += ch; n += 1 + int(ch)
        if n == N: return w
for _ in range(C): print(cls(*map(int, k.split(","))) if "," in k else rnd(0.5 if k == "rand" else float(k[1:])))
