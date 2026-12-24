"""Keep the words outside Theorem U (surplus of bare inner steps 2 or more in some stretch, whichever side is named O)."""
import sys
def sur(w):
    best = 9
    for O in (0, 1):
        m = c = 0
        for i in range(1, len(w) - 1):
            if w[i] == "0": c = max(0, c + (1 if i % 2 == O else -1))
            m = max(m, c)
        best = min(best, m)
    return best
if __name__ == "__main__": print("\n".join(dict.fromkeys(l.strip() for l in sys.stdin if sur(l.strip()) > 1)))
