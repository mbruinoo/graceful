"""Rook pictures (i, sigma(i)) of two solutions, translation pieces coloured; writes pictures.svg."""
from cpsum import solve
from minpieces import pieces
COL = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e", "#17becf", "#8c564b", "#e377c2"]
def panel(h, s, x0, title, cell=7):
    sig = solve(h, s); n = len(sig); P = pieces(sig)
    out = [f'<text x="{x0}" y="18" font-size="13" font-family="sans-serif">{title}</text>',
           f'<rect x="{x0}" y="28" width="{n*cell}" height="{n*cell}" fill="none" stroke="#999"/>']
    for k, (a, b, d) in enumerate(P):
        c = COL[k % len(COL)] if len(P) <= 8 else COL[(0 if d % 2 else 1 + (d > 0)) % len(COL)]
        for i in range(a, b+1):
            out.append(f'<rect x="{x0+(i-1)*cell+1}" y="{28+(n-(i+d))*cell+1}" width="{cell-2}" height="{cell-2}" fill="{c}"/>')
    return out, n*cell
a, w1 = panel(24, 7, 10, "R7: h=24, s=7 (n=42)")
b, w2 = panel(40, 25, 40 + w1, "slide: h=40, s=25 (n=56)", 6)
W = 60 + w1 + w2; Hh = 40 + max(w1, w2)
open("pictures.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" style="background:#fff">' + ''.join(a + b) + '</svg>')
print("wrote pictures.svg")
