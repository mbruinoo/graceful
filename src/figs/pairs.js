// Two pictures for src/lobster/PAIRS.md. Run: node src/figs/pairs.js  -> figures/pairs_two_children.png, figures/pairs_two_legs.png
const { chromium } = require("playwright");
const INK = "#111", BLUE = "#2b6cb0", GREEN = "#2f855a", GREY = "#9ca3af";
const node = (x, y, t, fill = "#fff") => `<circle cx="${x}" cy="${y}" r="15" fill="${fill}" stroke="${INK}" stroke-width="2"/><text x="${x}" y="${y + 5}" text-anchor="middle" font-size="15">${t}</text>`;
const text = (x, y, t, s = 17, c = INK) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="${s}" fill="${c}">${t}</text>`;
function diagram() {                       // one spine node (3), children 9 8 7 6, grandchildren 0 1 2 under 9 and 4 5 under 6
  const X = i => 80 + i * 82, Y = 330;
  const E = [[3, 9, INK], [3, 8, INK], [3, 7, INK], [3, 6, INK], [0, 9, BLUE], [1, 9, BLUE], [2, 9, BLUE], [4, 6, GREEN], [5, 6, GREEN]];
  const seen = new Set(E.map(([a, b]) => b - a)); if (seen.size !== 9) throw new Error("not graceful");
  let s = `<line x1="${X(0)}" y1="${Y}" x2="${X(9)}" y2="${Y}" stroke="${GREY}"/>`;
  for (const [a, b, c] of E) { const r = (X(b) - X(a)) / 2; s += `<path d="M ${X(a)} ${Y} A ${r} ${r * 0.72} 0 0 1 ${X(b)} ${Y}" fill="none" stroke="${c}" stroke-width="2.5"/>` + text((X(a) + X(b)) / 2, Y - r * 0.72 - 3, b - a, 13, c); }
  for (let i = 0; i < 10; i++) s += node(X(i), Y, i, i === 3 ? "#ffe98a" : "#fff");
  s += text(X(3), Y + 36, "spine node", 15) + text(X(7.5), Y + 36, "its four neighbours", 15);
  s += text(450, 396, "Every node two steps out hangs on 9 (blue) or on 6 (green): the first and the last neighbour.", 16);
  s += text(450, 420, "So at most two neighbours can carry leaves.", 16);
  return [900, 440, s];
}
function legs() {                          // add two legs of 2 nodes: 11 -> 1111
  let s = "";
  const star = (cx, cy, dirs, lab) => { let e = "", v = "";
    dirs.forEach(([dx, dy], i) => { const a = [cx + dx * 62, cy + dy * 62], b = [cx + dx * 124, cy + dy * 124];
      e += `<path d="M ${cx} ${cy} L ${a[0]} ${a[1]} L ${b[0]} ${b[1]}" fill="none" stroke="${i > 1 ? BLUE : INK}" stroke-width="2.5"/>`;
      v += node(a[0], a[1], lab[1 + 2 * i] ?? "") + node(b[0], b[1], lab[2 + 2 * i] ?? ""); });
    return e + v + node(cx, cy, lab[0] ?? "", "#ffe98a"); };
  s += star(180, 170, [[-1, 0], [1, 0]], [1, 4, 0, 3, 2]);
  s += text(180, 330, "two legs: an α-labelling exists", 17) + text(180, 354, "(every edge joins one of 0,1,2 to one of 3,4)", 15);
  s += `<text x="385" y="176" text-anchor="middle" font-size="34">&#8594;</text>` + text(385, 205, "add two legs", 14, BLUE);
  s += star(590, 170, [[-1, 0], [1, 0], [0, -1], [0, 1]], []);
  s += text(590, 330, "four legs: graceful, but no α-labelling", 17);
  const L = [1, 4, 0, 3, 2]; const d = new Set([[0, 1], [1, 2], [0, 3], [3, 4]].map(([a, b]) => Math.abs(L[a] - L[b]))); if (d.size !== 4) throw new Error("left not graceful");
  return [770, 370, s];
}
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const [name, f] of [["pairs_two_children", diagram], ["pairs_two_legs", legs]]) {
    const [w, h, s] = f(); await p.setViewportSize({ width: w, height: h });
    await p.setContent(`<body style="margin:0;background:#fff;font-family:sans-serif"><svg width="${w}" height="${h}">${s}</svg></body>`);
    await p.screenshot({ path: `figures/${name}.png` });
  }
  await b.close();
})();
