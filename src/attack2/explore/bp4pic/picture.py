# picture.py: draw one member of a linear family as arcs u -> v on the line 0..4K+2.
#   o-part arcs above the line, e-part arcs below.  Arcs of growing blocks (the eight mirrored
#   half-quarters) are coloured by quarter; arcs of constant blocks (repairs) are drawn black.
# usage: python3 picture.py FAMILY.json K out.svg
import sys, json

F = json.load(open(sys.argv[1])); K = int(sys.argv[2]); out = sys.argv[3]
i = (K - F["K0"]) // F["D"]; assert F["K0"] + F["D"] * i == K
X = 8; M = 20; W = (4 * K + 3) * X + 2 * M; H = 2 * K * X // 2 + 80; Y = H // 2
col = ["#1b7837", "#2166ac", "#b2182b", "#e08214"]
el = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
      f'<rect width="{W}" height="{H}" fill="white"/>',
      f'<line x1="{M}" y1="{Y}" x2="{W - M}" y2="{Y}" stroke="#888"/>']
for q in range(5):
    x = M + q * K * X
    el.append(f'<line x1="{x}" y1="{Y - 6}" x2="{x}" y2="{Y + 6}" stroke="#000"/>')
    el.append(f'<text x="{x}" y="{Y + 4 * X if q % 2 else Y - 3 * X}" font-size="12" text-anchor="middle">{q}K</text>')
for p, s, v, n, a_s, a_v, a_n in F["blocks"]:
    s, v, n = s + a_s * i, v + a_v * i, n + a_n * i
    for j in range(n):
        u = s + j; w = v + n - 1 - j
        if u == w:
            c = "#000"; el.append(f'<circle cx="{M + u * X}" cy="{Y}" r="3" fill="none" stroke="{c}"/>'); continue
        x1, x2 = M + u * X, M + w * X; r = abs(x2 - x1) / 2; sweep = 1 if (p == "o") == (x2 > x1) else 0
        c = col[min(3, (u + w) // (2 * K))] if a_n > 0 else "#000"
        wdt = 1 if a_n > 0 else 1.6
        el.append(f'<path d="M{x1},{Y} A{r},{r} 0 0 {sweep} {x2},{Y}" fill="none" stroke="{c}" stroke-width="{wdt}" opacity="0.85"/>')
        el.append(f'<circle cx="{x2}" cy="{Y}" r="1.6" fill="{c}"/>')
el.append(f'<text x="{M}" y="16" font-size="13">K = {K}: o-part above the line, e-part below; coloured = the eight mirrored half-quarters, black = repairs; dot = target end</text>')
el.append("</svg>")
open(out, "w").write("\n".join(el)); print("wrote", out)
