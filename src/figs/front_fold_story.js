// Still storyboards for the next version of the fold animation (src/figs/front_fold.js): the standard drawing and the
// linear diagram get equal space instead of a corner inset. Three layouts, six moments each, for the author to choose.
//   figures/story_a_stacked.png   800 x 640, standard graph above, linear diagram below
//   figures/story_b_wide.png      1200 x 480, side by side, half each
//   figures/story_c_square.png    800 x 600, side by side, half each (smaller unit)
// Run: node src/figs/front_fold_story.js      (needs playwright with chromium)
const { chromium } = require("playwright");
const LAB = [0, 5, 1, 4, 2, 3];
const TREE = [{ c: 1, p: 0, deg: 0 }, { c: 2, p: 0, deg: -135 }, { c: 3, p: 0, deg: -50 }, { c: 4, p: 1, deg: -50 }, { c: 5, p: 1, deg: 40 }];
TREE.forEach(e => { e.k = Math.abs(LAB[e.c] - LAB[e.p]); });
const GROUND = [0, 5, -1, 4, 8, 7], nodeAt = []; LAB.forEach((k, v) => { nodeAt[k] = v; });
const RED = "#d0021b";

function tree(len) {                                  // len(e) = drawn length of edge e; returned centred on 0,0
  const pos = [[0, 0]];
  TREE.forEach(e => { const a = e.deg * Math.PI / 180, L = len(e); pos[e.c] = [pos[e.p][0] + L * Math.cos(a), pos[e.p][1] + L * Math.sin(a)]; });
  const xs = pos.map(q => q[0]), ys = pos.map(q => q[1]), mx = (Math.min(...xs) + Math.max(...xs)) / 2, my = (Math.min(...ys) + Math.max(...ys)) / 2;
  return pos.map(q => [q[0] - mx, q[1] - my]);
}
const node = (x, y, R, t) => `<circle cx="${x}" cy="${y}" r="${R}" fill="#fff" stroke="#111" stroke-width="${R / 7}"/><text x="${x}" y="${y + R * 0.4}" text-anchor="middle" font-size="${R * 1.2}">${t}</text>`;
const lab = (x, y, R, t, col) => `<circle cx="${x}" cy="${y}" r="${R * 0.7}" fill="#fff"/><text x="${x}" y="${y + R * 0.4}" text-anchor="middle" font-size="${R * 1.2}" font-style="italic" style="fill:${col}">${t}</text>`;

// straight-edged drawing: pts = node positions, ends = per edge [nodeA, nodeB]
function straight(cx, cy, pts, R, ends, red) {
  let h = "";
  ends.forEach(([a, b], i) => { const col = red && red[i] ? RED : "#111";
    h += `<line x1="${cx + pts[a][0]}" y1="${cy + pts[a][1]}" x2="${cx + pts[b][0]}" y2="${cy + pts[b][1]}" stroke="${col}" stroke-width="${R / 6}"/>`; });
  ends.forEach(([a, b], i) => { h += lab(cx + (pts[a][0] + pts[b][0]) / 2, cy + (pts[a][1] + pts[b][1]) / 2, R, TREE[i].k, red && red[i] ? RED : "#111"); });
  pts.forEach((q, v) => { h += node(cx + q[0], cy + q[1], R, LAB[v]); });
  return h;
}
// the row: slot[v] = where node v sits (in units), left[i] = left end of arc i (in units)
function row(x0, LY, U, R, slot, left, red, x1, x2) {
  let h = `<line x1="${x1}" x2="${x2}" y1="${LY}" y2="${LY}" stroke="#ccc" stroke-width="1.5"/>`;
  left.forEach((a, i) => { const k = TREE[i].k, xa = x0 + a * U, xb = x0 + (a + k) * U, hh = 4 / 3 * k * U / 2, col = red && red[i] ? RED : "#111";
    h += `<path d="M${xa} ${LY} C${xa} ${LY - hh} ${xb} ${LY - hh} ${xb} ${LY}" fill="none" stroke="${col}" stroke-width="${R / 6}"/>`; });
  left.forEach((a, i) => { const k = TREE[i].k; h += lab(x0 + (a + k / 2) * U, LY - 0.75 * 4 / 3 * k * U / 2, R, k, red && red[i] ? RED : "#111"); });
  slot.forEach((s, v) => { h += node(x0 + s * U, LY, R, LAB[v]); });
  return h;
}
const cap = (x, y, t) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="17">${t}</text>`;
const ENDS = TREE.map(e => [e.p, e.c]);

// L: W,H canvas; A = {cx,cy} centre of the standard panel; B = {cx, cy (plane stage), LY, x1, x2} the linear panel; U, R, EQ
function moments(L) {
  const { W, H, A, B, U, R, EQ } = L, std = tree(() => EQ), scaled = tree(e => e.k * U);
  const jum = B.cx - 3.5 * U, fin = B.cx - 2.5 * U;
  const leftJ = TREE.map(e => Math.min(GROUND[e.c], GROUND[e.p])), leftF = TREE.map(e => Math.min(LAB[e.c], LAB[e.p]));
  const loopLeft = [0, 2, 0, 2, 3], loopRed = [false, true, false, true, true], loopEnds = loopLeft.map((a, i) => [nodeAt[a], nodeAt[a + TREE[i].k]]);
  const sA = "Standard graph form", sB = "Linear diagram form", capA = cap(A.cx, A.cap, sA), capB = cap(B.cx, B.cap, sB);
  const div = L.div || "";
  return [
    ["1  the tree alone, centred", straight(W / 2, H / 2, std, R, ENDS)],
    ["2  snapshot: two equal copies part", div + straight(A.cx, A.cy, std, R, ENDS) + capA + straight(B.cx, B.cy, std, R, ENDS)],
    ["3  one copy is pushed out to scale", div + straight(A.cx, A.cy, std, R, ENDS) + capA + straight(B.cx, B.cy, scaled, R, ENDS)],
    ["4  it comes down onto the row, out of order", div + straight(A.cx, A.cy, std, R, ENDS) + capA + row(jum, B.LY, U, R, GROUND, leftJ, null, B.x1, B.x2)],
    ["5  folded into order", div + straight(A.cx, A.cy, std, R, ENDS) + capA + row(fin, B.LY, U, R, LAB, leftF, null, B.x1, B.x2) + capB],
    ["6  an arc slides: a loop, red in both", div + straight(A.cx, A.cy, std, R, loopEnds, loopRed) + capA + row(fin, B.LY, U, R, LAB, loopLeft, loopRed, B.x1, B.x2) + capB],
  ];
}

const LAYOUTS = {
  story_a_stacked: { W: 800, H: 640, U: 70, R: 15, EQ: 105, A: { cx: 400, cy: 112, cap: 232 }, B: { cx: 400, cy: 425, LY: 560, cap: 610, x1: 60, x2: 740 },
    div: `<line x1="40" x2="760" y1="250" y2="250" stroke="#ddd" stroke-width="1"/>` },
  story_b_wide: { W: 1200, H: 480, U: 60, R: 15, EQ: 120, A: { cx: 300, cy: 220, cap: 440 }, B: { cx: 900, cy: 225, LY: 380, cap: 440, x1: 625, x2: 1175 },
    div: `<line x1="600" x2="600" y1="30" y2="450" stroke="#ddd" stroke-width="1"/>` },
  story_c_square: { W: 800, H: 600, U: 40, R: 12, EQ: 92, A: { cx: 200, cy: 280, cap: 540 }, B: { cx: 600, cy: 285, LY: 440, cap: 540, x1: 415, x2: 785 },
    div: `<line x1="400" x2="400" y1="40" y2="560" stroke="#ddd" stroke-width="1"/>` },
};

(async () => {
  const b = await chromium.launch();
  for (const [name, L] of Object.entries(LAYOUTS)) {
    const cells = moments(L).map(([t, svg]) => `<div><p>${t}</p><svg width="${L.W * 0.7}" height="${L.H * 0.7}" viewBox="0 0 ${L.W} ${L.H}">${svg}</svg></div>`).join("");
    const pg = await b.newPage({ viewport: { width: Math.round(L.W * 0.7 * 3 + 80), height: 100 }, deviceScaleFactor: 2 });
    await pg.setContent(`<!doctype html><meta charset="utf-8"><style>body{margin:16px;background:#fff;font-family:"Liberation Serif",serif}
      #g{display:grid;grid-template-columns:repeat(3,auto);gap:14px 14px}svg{border:1px solid #bbb;display:block}p{margin:0 0 4px;font-size:17px}
      text{font-family:"Liberation Serif",serif;fill:#111}</style><div id="g">${cells}</div>`);
    await (await pg.$("#g")).screenshot({ path: "figures/" + name + ".png" });
    await pg.close();
  }
  await b.close();
})();
