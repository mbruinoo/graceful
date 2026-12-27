// One lobster, lit up a layer at a time: who has shown which part to be graceful. Eight frames of three seconds.
// Sources (README section 43 and LITERATURE.md, read 27 Dec 2026):
//   1, 2  path and caterpillar: Rosa 1967 (Classical)
//   3     at most 3 edges per node: Younso, hexagon 2611.01156v1, 27 Nov 2026, preprint, not peer reviewed (his table
//         was checked here: Observation). Luiz 2018, thesis, Theorem 4.4: alpha-labellings for part of the class.
//   4     this notebook, 2026: README 43.3 (alpha-labellings for the whole class, exact exceptions; Proved,
//         computer-assisted) and 43.1, 43.2, 43.4 (the two spine ends on chosen numbers, under the conditions there)
//   5     at most 4 edges per node: claimed in a public repository, Dec 2026 (LITERATURE.md, sparklesviii); checked here
//         (tools/meet/referee/degree4_claim_check.md, ledger row 339: stands by our check, Observation, one session)
//   A, B  joining (README 44, Proved): the rule is Kotzig 1973, Lemma 5, and Chen, Lu and Yeh 1997, Theorem 1; the choice
//         of node is this notebook's. Shown between frames 4 and 5, as two pictures of their own.
//   6     any number of branches: open. Bermond's conjecture; the year 1979 is from memory, not from LITERATURE.md
//   figures/lobsters_who_proved_what.gif   24 s
// Run: node src/figs/lobsters_who_proved_what.js      (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const W = 1200, H = 540, FPS = 20, SY = 285, X = i => 150 + i * 100, R = 12;
const INK = "#111", BLUE = "#2b6cb0", GREEN = "#2f855a", YEL = "#ffe98a", PURPLE = "#805ad5", GREY = "#9ca3af";
const nodes = [], edges = [];                         // node: {x, y, layer}; edge: {a, b, layer}
const add = (x, y, layer, parent) => { nodes.push({ x, y, layer }); if (parent != null) edges.push({ a: parent, b: nodes.length - 1, layer }); return nodes.length - 1; };
const spine = []; for (let i = 0; i < 10; i++) spine.push(add(X(i), SY, 1, i ? spine[i - 1] : null));
// what hangs at a spine node: a leaf (layer 2), then perhaps a second node (a leg of 2 nodes) or two leaves (layer 3)
const hang = (i, dir, kind, l1 = 2, l2 = 3, dx = 0) => { const x = X(i) + dx, a = add(x, SY + dir * 72, l1, spine[i]);
  if (kind === "leg") add(x, SY + dir * 144, l2, a);
  if (kind === "fork") { add(x - 27, SY + dir * 140, l2, a); add(x + 27, SY + dir * 140, l2, a); } return a; };
hang(1, 1, "leaf"); hang(2, -1, "leg"); hang(4, 1, "fork"); hang(5, -1, "leaf"); hang(6, 1, "leg"); hang(8, -1, "fork");
// layer 5: a second branch here and there, so that some node has 4 edges
hang(3, -1, "leaf", 5, 5); hang(5, 1, "leg", 5, 5); hang(7, 1, "fork", 5, 5);
// layer 6: any number of branches
hang(2, 1, "fork", 6, 6, -30); hang(2, 1, "leg", 6, 6, 30); hang(2, -1, "leaf", 6, 6, -42);
hang(6, -1, "fork", 6, 6, -46); hang(6, -1, "fork", 6, 6, 46); hang(6, 1, "leaf", 6, 6, 42); hang(8, 1, "leg", 6, 6);
{ const a = nodes.length - 2; add(nodes[a].x - 30, nodes[a].y + 66, 6, a); }
const COL = { 1: INK, 2: BLUE, 3: GREEN, 5: PURPLE, 6: GREY };
const STEPS = [
  { layer: 1, who: "Rosa, 1967", what: ["A path has a graceful labelling"], key: "a path: Rosa 1967", chip: INK },
  { layer: 2, who: "Rosa, 1967", what: ["Leaves on the spine (a caterpillar): graceful"], key: "leaves on the spine: Rosa 1967", chip: BLUE },
  { layer: 3, who: "Younso, 2026 (preprint, not peer reviewed)", what: ["Branches two steps deep, at most 3 edges per node: graceful",
      "Luiz (2018) gave \u03b1-labellings for part of this class"], key: "at most 3 edges per node: Younso 2026", chip: GREEN },
  { layer: 4, who: "This notebook, 2026 (computer-assisted)", what: ["The same class: \u03b1-labellings for all of it, with the exceptions listed exactly,",
      "and results that put the two spine ends on chosen numbers"], key: "\u03b1, and the two spine ends: this notebook 2026", chip: YEL },
  { scene: "A", who: "Joining rule: Kotzig 1973; Chen, Lu and Yeh 1997. The choice of node: this notebook, 2026",
    what: ["Join any node of such a caterpillar, by one new edge, to any node of any graceful tree: graceful",
      "(the other tree has at most twice as many nodes as the caterpillar has on the chosen node\u2019s side)"] },
  { scene: "B", who: "This notebook, 2026", what: ["Lobsters join by their spine ends; rows of caterpillars join by any edge",
      "(for the classes and sizes of section 44 of the notebook)"] },
  { layer: 5, who: "A public claim, December 2026; it stands by our check (not refereed)", what: ["At most 4 edges per node: graceful"], key: "at most 4 edges per node: public claim 2026", chip: PURPLE },
  { layer: 6, who: "Open", what: ["Any number of branches: not known to be graceful (Bermond\u2019s conjecture, 1979)"], key: "any number of branches: open", chip: GREY },
];
const op = (layer, cur, w) => layer < cur ? 1 : layer === cur ? w : 0;
function mainTree(cur, w) {                           // the lobster, layers below cur in full, layer cur at opacity w
  let h = "";
  if (cur >= 4) for (const v of [spine[0], spine[9]]) h += `<circle cx="${nodes[v].x}" cy="${nodes[v].y}" r="${R + 9}" fill="${YEL}" opacity="${op(4, cur, w)}"/>`;
  for (const e of edges) { const o = op(e.layer, cur, w); if (!o) continue; const a = nodes[e.a], b = nodes[e.b];
    h += `<line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" stroke="${COL[e.layer]}" stroke-width="2.6" opacity="${o}" ${e.layer === 6 ? 'stroke-dasharray="5 5"' : ""}/>`; }
  for (const v of nodes) { const o = op(v.layer, cur, w); if (!o) continue;
    h += `<circle cx="${v.x}" cy="${v.y}" r="${R}" fill="${v.layer === 6 ? "#fff" : COL[v.layer]}" stroke="${COL[v.layer]}" stroke-width="2.4" opacity="${o}" ${v.layer === 6 ? 'stroke-dasharray="4 4"' : ""}/>`; }
  return h;
}
// the two joining pictures (README 44). Solid nodes: the caterpillar or lobster of the theorem; open nodes: any graceful tree.
const dot = (x, y, open) => `<circle cx="${x}" cy="${y}" r="${R}" fill="${open ? "#fff" : INK}" stroke="${INK}" stroke-width="2.4"/>`;
const seg = (x1, y1, x2, y2, join) => (join ? `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${YEL}" stroke-width="13" stroke-linecap="round"/>` : "") +
  `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${INK}" stroke-width="2.6"/>`;
function sceneA() {                                   // a caterpillar of 16 nodes, at most 3 edges per node; one node chosen; another tree joined there
  let e = "", d = ""; const y = 300, x = i => 120 + i * 68, leaves = { 1: 1, 2: -1, 4: 1, 5: -1, 7: 1, 8: -1 };
  for (let i = 0; i < 9; i++) e += seg(x(i), y, x(i + 1), y);
  for (const i in leaves) e += seg(x(+i), y, x(+i), y + leaves[i] * 70);
  const cx = x(5), cy = y - 70;                       // the chosen node: a leaf, to show that it may be anywhere
  d += `<circle cx="${cx}" cy="${cy}" r="${R + 9}" fill="${YEL}"/>`;
  for (let i = 0; i < 10; i++) d += dot(x(i), y); for (const i in leaves) d += dot(x(+i), y + leaves[i] * 70);
  const B = [[900, 185], [975, 145], [975, 235], [1050, 110], [1050, 180], [1050, 265], [1120, 225], [880, 265], [800, 148]], BE = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6], [0, 7], [7, 8]];
  for (const [a, b] of BE) e += seg(...B[a], ...B[b]);
  e += seg(cx, cy, ...B[8], true);
  B.forEach(q => { d += dot(q[0], q[1], true); });
  return e + d + `<text x="960" y="325" text-anchor="middle" font-size="16">any graceful tree, joined at any of its nodes</text><text x="${x(4.5)}" y="${y + 115}" text-anchor="middle" font-size="16">the chosen node may be any node of the caterpillar</text>`;
}
function sceneB() {                                   // three lobsters joined end to end by their spine ends
  let e = "", d = ""; const y = 290, ends = [];
  for (let k = 0; k < 3; k++) { const x0 = 95 + k * 370, x = i => x0 + i * 62;
    for (let i = 0; i < 4; i++) e += seg(x(i), y, x(i + 1), y);
    const hangs = [[1, -1, k % 2 ? 2 : 1], [2, 1, k === 1 ? 1 : 2], [3, -1, 1]];
    for (const [i, dir, len] of hangs) { e += seg(x(i), y, x(i), y + dir * 64); if (len === 2) e += seg(x(i), y + dir * 64, x(i), y + dir * 128); }
    ends.push([x(0), x(4)]);
    for (let i = 0; i < 5; i++) d += dot(x(i), y);
    for (const [i, dir, len] of hangs) { d += dot(x(i), y + dir * 64); if (len === 2) d += dot(x(i), y + dir * 128); } }
  let rings = "";
  for (let k = 0; k < 2; k++) { e += seg(ends[k][1], y, ends[k + 1][0], y, true);
    rings += `<circle cx="${ends[k][1]}" cy="${y}" r="${R + 9}" fill="${YEL}"/><circle cx="${ends[k + 1][0]}" cy="${y}" r="${R + 9}" fill="${YEL}"/>`; }
  return rings + e + d;
}
const pic = (si, w) => STEPS[si].scene === "A" ? sceneA() : STEPS[si].scene === "B" ? sceneB() : mainTree(STEPS[si].layer, w);
function frame(si, w) {                               // step si arriving (w from 0 to 1); the title cross-fades
  const n = STEPS.length, prev = (si + n - 1) % n, swap = si === 0 || STEPS[si].scene || STEPS[prev].scene;
  let h = swap ? `<g opacity="${1 - w}">${pic(prev, 1)}</g><g opacity="${w}">${pic(si, 1)}</g>` : pic(si, w);
  const text = (s, o) => { const t = STEPS[s], long = t.who.length > 70; let g = `<g opacity="${o}"><text x="600" y="44" text-anchor="middle" font-size="${long ? 21 : 27}">${t.who}</text>`;
    t.what.forEach((ln, j) => { g += `<text x="600" y="${74 + j * 23}" text-anchor="middle" font-size="18">${ln}</text>`; }); return g + "</g>"; };
  h += text(prev, Math.max(0, 1 - 2 * w)) + text(si, Math.max(0, 2 * w - 1));
  // the key belongs to the big lobster: two rows of three, hidden during the joining pictures
  const keyFor = (s, o, wNew) => { let x = 60, y = H - 52, g = ""; STEPS.filter((t, j) => t.key && j <= s).forEach((t, j) => { if (j === 3) { x = 60; y = H - 24; }
    g += `<g opacity="${o * (STEPS.indexOf(t) === s ? wNew : 1)}"><circle cx="${x}" cy="${y - 5}" r="8" fill="${t.chip}" ${t.chip === GREY ? 'fill-opacity="0" stroke="#9ca3af" stroke-width="2" stroke-dasharray="3 3"' : ""}/><text x="${x + 15}" y="${y}" font-size="15">${t.key}</text></g>`; x += 370; }); return g; };
  if (swap) h += (STEPS[prev].scene ? "" : keyFor(prev, 1 - w, 1)) + (STEPS[si].scene ? "" : keyFor(si, w, 1)); else h += keyFor(si, 1, w);
  return h;
}

(async () => {
  const frames = []; const FADE = 0.6, n = Math.round(FADE * FPS);
  for (let si = 0; si < STEPS.length; si++) { for (let f = 1; f < n; f++) { const x = f / n; frames.push([frame(si, x * x * (3 - 2 * x)), 1 / FPS]); }
    frames.push([frame(si, 1), 3 - (n - 1) / FPS]); }
  // the loop restarts by fading the whole tree out under the last title: start frame 0 from an empty picture
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "lobsters-")), b = await chromium.launch(), pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.setContent(`<!doctype html><style>html,body{margin:0;background:#fff}svg{display:block}text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}</style><svg id="s" width="${W}" height="${H}"></svg>`);
  let list = "";
  for (let i = 0; i < frames.length; i++) { const f = path.join(tmp, String(i).padStart(4, "0") + ".png");
    await pg.evaluate(h => { document.getElementById("s").innerHTML = h; }, frames[i][0]); await pg.screenshot({ path: f });
    list += "file '" + f + "'\nduration " + frames[i][1].toFixed(2) + "\n"; }
  await b.close(); fs.writeFileSync(path.join(tmp, "list.txt"), list);
  const out = "figures/lobsters_who_proved_what.gif", total = Math.round(frames.reduce((a, f) => a + f[1], 0) * 100);
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(tmp, "list.txt"), "-fps_mode", "vfr",
    "-vf", "scale=1000:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=48[p];[b][p]paletteuse=dither=none",
    "-final_delay", String(Math.round(frames[frames.length - 1][1] * 100)), "-loop", "0", out]);
  { const g = fs.readFileSync(out), at = []; let sum = 0;                    // make the delays add up exactly
    const skip = i => { while (g[i]) i += g[i] + 1; return i + 1; };
    let i = 13 + (g[10] & 0x80 ? 3 << ((g[10] & 7) + 1) : 0);
    while (g[i] !== 0x3b) { if (g[i] === 0x21) { if (g[i + 1] === 0xf9) { at.push(i + 4); sum += g.readUInt16LE(i + 4); } i = skip(i + 2); }
      else { const f = g[i + 9]; i = skip(i + 10 + (f & 0x80 ? 3 << ((f & 7) + 1) : 0) + 1); } }
    const lastAt = at[at.length - 1]; g.writeUInt16LE(g.readUInt16LE(lastAt) + total - sum, lastAt); fs.writeFileSync(out, g); }
  const deg = nodes.map(() => 0); edges.forEach(e => { deg[e.a]++; deg[e.b]++; });
  const maxDeg = L => { const d = nodes.map(() => 0); edges.filter(e => e.layer <= L).forEach(e => { d[e.a]++; d[e.b]++; }); return Math.max(...d); };
  console.log("most edges at a node, by layer:", [1, 2, 3, 5, 6].map(L => L + ":" + maxDeg(L)).join(" "), "|", total / 100, "s,", Math.round(fs.statSync(out).size / 1024) + " KB", tmp);
})();
