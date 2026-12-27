// The note "α-labellings of subcubic lobsters" (notes/note_placement/note.md) for a reader who knows none of the words.
// Brief: notes/briefs/2026-12-27_layperson_gif.md. Statements: the note's Theorems 1, 4, 5 and 6, README 43.1-43.4, 44.
// Every labelling shown is found here by search and checked here from the definition; the five trees and the first two
// members of the family are searched to the end here and have none (the note proves it for the whole family).
//   figures/paper_for_everyone.gif          (1000 x 600, loops)
//   figures/paper_for_everyone_result.png   (the still of the result frame)
// Run: node src/figs/paper_for_everyone.js [directory for still frames]      (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const W = 1000, H = 600, FPS = 20, FADE = 0.5;
const INK = "#111", BLUE = "#2b6cb0", GREEN = "#2f855a", YEL = "#ffe98a", GREY = "#6b7280", RED = "#c53030";
const must = (c, m) => { if (!c) throw new Error("check failed: " + m); };

// ---------- trees ----------
// A word: one letter per spine node. 0 nothing hangs, L one leaf, P a path of 2 nodes, C a node carrying two leaves.
// ends = true adds one more node at each end of the spine (the convention of the note's exception list).
function lobster(word, ends) {
  const m = word.length, E = [], nodes = [];                  // node: {col, depth, dx}; depth 0 is the path
  const add = (col, depth, dx, parent) => { nodes.push({ col, depth, dx }); if (parent != null) E.push([parent, nodes.length - 1]); return nodes.length - 1; };
  for (let i = 0; i < m; i++) add(i, 0, 0, i ? i - 1 : null);
  for (let i = 0; i < m; i++) { const c = word[i]; if (c === "0") continue; const a = add(i, 1, 0, i);
    if (c === "P") add(i, 2, 0, a); if (c === "C") { add(i, 2, -1, a); add(i, 2, 1, a); } }
  if (ends) { add(-1, 0, 0, 0); add(m, 0, 0, m - 1); }
  const n = nodes.length, deg = Array(n).fill(0); E.forEach(([a, b]) => { deg[a]++; deg[b]++; });
  must(E.length === n - 1, "a tree has one edge fewer than nodes");
  must(Math.max(...deg) <= 3, "at most 3 edges per node: " + word);
  return { n, E, nodes, word, deg };
}
// All-or-nothing search for an α-labelling: distinct numbers 0..n-1, distinct differences, one side below a gap.
function alpha({ n, E }) {
  const adj = [...Array(n)].map(() => []); E.forEach(([a, b]) => { adj[a].push(b); adj[b].push(a); });
  const order = [0], par = [-1], side = [0];
  for (let i = 0; i < order.length; i++) for (const v of adj[order[i]]) if (v !== par[order[i]]) { par[v] = order[i]; side[v] = 1 - side[order[i]]; order.push(v); }
  for (const low of [0, 1]) {
    const k = side.filter(s => s === low).length, f = Array(n).fill(-1), used = Array(n).fill(false), diff = Array(n).fill(false);
    const rec = i => { if (i === n) return true; const v = order[i], p = par[v], isLow = side[v] === low;
      for (let x = isLow ? 0 : k; x < (isLow ? k : n); x++) { if (used[x]) continue;
        const d = p < 0 ? 0 : Math.abs(x - f[p]); if (p >= 0 && diff[d]) continue;
        f[v] = x; used[x] = true; if (p >= 0) diff[d] = true;
        if (rec(i + 1)) return true;
        used[x] = false; if (p >= 0) diff[d] = false; }
      return false; };
    if (rec(0)) return { f, k };
  }
  return null;
}

// ---------- the one example, used in frames 1 to 3 and 6 ----------
const T = lobster("LP0L", true), N = T.n, LAB = alpha(T);
must(N >= 9 && N <= 11 && LAB, "the example has an α-labelling");
const F = LAB.f, K = LAB.k, diffs = T.E.map(([a, b]) => Math.abs(F[a] - F[b]));
must([...F].sort((a, b) => a - b).every((x, i) => x === i), "numbers 0..n-1 once each");
must([...diffs].sort((a, b) => a - b).every((x, i) => x === i + 1), "differences 1..n-1 once each");
must(T.E.every(([a, b]) => Math.min(F[a], F[b]) <= K - 1 && Math.max(F[a], F[b]) >= K), "every arc is above the gap");
console.log("example", T.word, N, "nodes; numbers", F.join(" "), "; differences", diffs.join(" "), "; gap between", K - 1, "and", K);
const treePos = T.nodes.map(v => [225 + (v.col + 1) * 110, 255 + v.depth * 105]);
const LX = i => 95 + i * 90, LY = 515;
const linePos = F.map(x => [LX(x), LY]);

// ---------- the exceptions (note, Theorem 1) ----------
const SINGLES = ["0PL", "0CL", "LCL", "00CL", "0PCL"].map(w => lobster(w, true));
const FAMILY = ["0P0", "0P0P0P0"].map(w => lobster(w, true));
must(SINGLES.map(t => t.n).join() === "8,9,10,10,12", "node counts of the five trees");
must(FAMILY.map(t => t.n).join() === "7,15", "node counts of the family");
for (const t of [...SINGLES, ...FAMILY]) must(!alpha(t), "no α-labelling: " + t.word);
console.log("searched to the end, no α-labelling:", [...SINGLES, ...FAMILY].map(t => t.word + "(" + t.n + ")").join(" "));

// ---------- the lobster of frame 5 and the two of frame 7 ----------
const BIG = lobster("LPCLP", true);
const PIECES = ["0LPLPPL0LP0", "0PLLP0PLPL0"].map(w => lobster(w, false));
for (const p of PIECES) must(p.n >= 22 && !p.word.includes("000") && !p.word.includes("C"), "a piece of the kind of Theorem 4: " + p.word + " " + p.n);
must(!(PIECES[0].word + PIECES[1].word).includes("000"), "the joined spine has no three bare nodes");

// ---------- drawing ----------
const text = (x, y, s, size, o = {}) => `<text x="${x}" y="${y}" text-anchor="${o.anchor || "middle"}" font-size="${size}"${o.fill ? ` style="fill:${o.fill}"` : ""}${o.op != null ? ` opacity="${o.op}"` : ""}${o.it ? ' font-style="italic"' : ""}>${s}</text>`;
const title = (...ls) => ls.map((s, i) => text(500, 46 + i * 38, s, i ? 25 : 31)).join("");
const dot = (x, y, r, fill = "#fff", stroke = INK, sw = 2.4) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
const line = (a, b, col = INK, sw = 2.6) => `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${col}" stroke-width="${sw}" stroke-linecap="round"/>`;
const clamp = x => Math.max(0, Math.min(1, x)), ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };

// the example with its nodes moved a fraction m of the way from the tree shape to the number line
function example(m, o = {}) {
  const P = treePos.map((q, v) => [q[0] + (linePos[v][0] - q[0]) * m, q[1] + (linePos[v][1] - q[1]) * m]);
  let h = "", lab = "";
  T.E.forEach(([a, b], i) => {
    let [p, q] = [P[a], P[b]]; if (p[0] > q[0]) [p, q] = [q, p];
    const hh = m * (q[0] - p[0]) / 2 * 4 / 3, hot = o.hot === i;
    const d = `M${p[0]} ${p[1]} C${p[0]} ${p[1] - hh} ${q[0]} ${q[1] - hh} ${q[0]} ${q[1]}`;
    if (hot) h += `<path d="${d}" fill="none" stroke="${YEL}" stroke-width="14" stroke-linecap="round"/>`;
    h += `<path d="${d}" fill="none" stroke="${INK}" stroke-width="2.6"/>`;
    if (o.shown && o.shown(diffs[i])) { const x = (p[0] + q[0]) / 2, y = (p[1] + q[1]) / 2 - 0.75 * hh;
      lab += `<circle cx="${x}" cy="${y}" r="14" fill="${hot ? YEL : "#fff"}"/>` + text(x, y + 8, diffs[i], 24, { it: true, fill: BLUE }); } });
  P.forEach((q, v) => { h += dot(q[0], q[1], 20); if (o.numbers != null && F[v] < o.numbers) h += text(q[0], q[1] + 8, F[v], 24); });
  return h + lab;
}

// a small drawing of a tree, path across, branches below
function small(t, x0, y0, dx, dy, r, col = () => INK, ecol = () => INK, sw = 2.2) {
  const pos = t.nodes.map(v => [x0 + v.col * dx + v.dx * dx * 0.3, y0 + v.depth * dy]);
  return t.E.map(([a, b]) => line(pos[a], pos[b], ecol(a, b), sw)).join("") + pos.map((q, i) => dot(q[0], q[1], r, col(i), col(i), 1)).join("");
}

// Scenes: [seconds, function of the time within the scene]
const S = [];
S.push(["tree", 2.5, () => title("A tree: nodes joined by edges, with no loops.") + example(0)]);

S.push(["puzzle", 6, t => {
  const numbers = Math.floor(clamp((t - 0.4) / 1.2) * N), k = Math.floor((t - 1.9) / 0.3) + 1;   // differences ticked off so far
  const hot = k >= 1 && k <= N - 1 ? diffs.indexOf(k) : -1;
  let h = title("The puzzle: number the nodes 0, 1, 2, …", "so that the differences along the edges are 1, 2, 3, …, each exactly once.");
  h += example(0, { numbers, shown: d => d <= k, hot });
  h += text(195, 562, "differences:", 26, { anchor: "end" });
  for (let d = 1; d < N; d++) { const x = 240 + (d - 1) * 72;
    h += `<rect x="${x - 27}" y="534" width="54" height="40" rx="5" fill="${d <= k ? YEL : "#fff"}" stroke="#bbb"/>`;
    h += text(x, 563, d, 26, { it: true, fill: d <= k ? BLUE : "#bbb" }); }
  return h; }]);

S.push(["line", 4, t => title("Now move each node to its number on a line.", "The difference is the length of the arc.")
  + (ease((t - 0.5) / 1.6) > 0.01 ? line([LX(0) - 40, LY], [LX(N - 1) + 40, LY], "#ccc", 1.5).replace("/>", ` opacity="${ease((t - 0.5) / 1.6)}"/>`) : "")
  + example(ease((t - 0.5) / 1.6), { numbers: N, shown: () => true })]);

// frame 4: the open question
const SHAPES = [["0", "0", "0", "0"], ["LLL"], ["PPP"], ["C0L"], ["0LPCL0"]];
S.push(["open", 3.2, () => {
  let h = title("Since 1967, nobody knows whether", "every tree can be numbered this way.");
  const tr = (x, y, pts, es) => es.map(([a, b]) => line([x + pts[a][0], y + pts[a][1]], [x + pts[b][0], y + pts[b][1]])).join("") + pts.map(p => dot(x + p[0], y + p[1], 10, INK)).join("");
  h += tr(110, 250, [[0, 0], [60, 0], [120, 0], [180, 0]], [[0, 1], [1, 2], [2, 3]]);
  h += tr(450, 230, [[60, 50], [0, 0], [120, 0], [0, 100], [120, 100], [60, -20], [60, 120]], [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6]]);
  h += tr(700, 250, [[90, 0], [30, 60], [90, 60], [150, 60], [0, 120], [60, 120], [150, 120], [180, 0]], [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5], [3, 6], [0, 7]]);
  h += tr(150, 430, [[0, 0], [60, 40], [120, 0], [180, 40], [240, 0], [60, 110], [180, 110], [20, 110]], [[0, 1], [1, 2], [2, 3], [3, 4], [1, 5], [3, 6], [5, 7]]);
  h += tr(620, 410, [[0, 60], [70, 60], [140, 30], [140, 100], [210, 0], [210, 60], [70, 130], [0, 0]], [[0, 1], [1, 2], [1, 3], [2, 4], [2, 5], [1, 6], [0, 7]]);
  return h + text(500, 500, "?", 110, { fill: RED }); }]);

S.push(["lobster", 4.5, t => {
  let h = title("A lobster: a path, and nothing more than two edges away from it.", "Ours have at most 3 edges at every node.");
  const col = i => [INK, BLUE, GREEN][BIG.nodes[i].depth];
  const x0 = 200, y0 = 240, dx = 130, dy = 105, at = i => [x0 + BIG.nodes[i].col * dx + BIG.nodes[i].dx * dx * 0.3, y0 + BIG.nodes[i].depth * dy];
  const mark = BIG.deg.findIndex((d, i) => d === 3 && BIG.nodes[i].depth === 1);
  if (t > 1.5) { const [x, y] = at(mark); h += `<circle cx="${x}" cy="${y}" r="30" fill="${YEL}" opacity="${ease((t - 1.5) / 0.4)}"/>` + text(x + 40, y - 12, "3 edges", 24, { anchor: "start", op: ease((t - 1.5) / 0.4) }); }
  h += small(BIG, x0, y0, dx, dy, 15, col, (a, b) => col(BIG.nodes[a].depth > BIG.nodes[b].depth ? a : b), 3);
  [["the path", INK, 250], ["one edge away", BLUE, 420], ["two edges away", GREEN, 640]].forEach(([s, c, x]) => { h += dot(x, 545, 10, c, c) + text(x + 18, 553, s, 24, { anchor: "start" }); });
  return h; }]);

S.push(["result", 5.5, t => {
  let h = title("We show: apart from a few exceptions, every such lobster (3 nodes or more)", "can be numbered so that one gap between neighbours has every arc above it.")
    .replace('font-size="31"', 'font-size="27"').replace('font-size="25"', 'font-size="27"');
  const x = (LX(K - 1) + LX(K)) / 2, a = ease((t - 0.8) / 0.6);
  h += `<rect x="${x - 17}" y="150" width="34" height="${LY - 130}" fill="${YEL}" opacity="${a}"/>`;
  h += line([LX(0) - 40, LY], [LX(N - 1) + 40, LY], "#ccc", 1.5) + example(1, { numbers: N, shown: () => true });
  h += text(x, 582, "the gap: every arc is above it", 25, { op: a });
  h += text(15, 140, "computer-assisted proof", 20, { anchor: "start", fill: GREY });
  return h; }]);

S.push(["except", 5.5, () => {
  let h = title("Except five small trees and one family:", "none of them can be numbered with such a gap.");
  h += text(40, 156, "Five small trees", 26, { anchor: "start" });
  let x = 65;
  SINGLES.forEach(t => { const dx = 27, m = t.word.length; h += small(t, x + dx, 195, dx, 46, 8);
    h += text(x + dx * (m + 1) / 2, 325, t.n + " nodes", 22); x += dx * (m + 1) + 52; });
  h += text(40, 395, "One family", 26, { anchor: "start" });
  x = 65;
  FAMILY.forEach(t => { const dx = 40, m = t.word.length; h += small(t, x + dx, 435, dx, 46, 8);
    h += text(x + dx * (m + 1) / 2, 570, t.n + " nodes", 22); x += dx * (m + 1) + 70; });
  return h + text(x, 470, "then 23, 31, 39, …", 26, { anchor: "start" }); }]);

S.push(["join", 5.5, t => {
  let h = title("For larger ones we can also choose, within limits,", "the numbers at the two ends of the path. So pieces join up.");
  const dx = 40, dy = 58, y = 300, m0 = PIECES[0].word.length, a = ease((t - 1.2) / 1.0), gap = 150 - 75 * a;
  const x0 = 500 - gap / 2 - (m0 - 1) * dx, x1 = 500 + gap / 2, e0 = [x0 + (m0 - 1) * dx, y], e1 = [x1, y];
  const ring = ([x, yy]) => `<circle cx="${x}" cy="${yy}" r="18" fill="${YEL}"/>`;
  h += ring([x0, y]) + ring(e0) + ring(e1) + ring([x1 + (PIECES[1].word.length - 1) * dx, y]);
  if (t > 2.3) h += line(e0, e1, "#dd6b20", 8).replace("/>", ` opacity="${ease((t - 2.3) / 0.4)}"/>`);
  h += small(PIECES[0], x0, y, dx, dy, 9) + small(PIECES[1], x1, y, dx, dy, 9);
  if (t > 2.3) h += text(500, 258, "one new edge", 24, { op: ease((t - 2.3) / 0.4) });
  h += text(500, 500, "Yellow: the ends whose numbers we choose.", 24);
  h += text(500, 558, "Only under the conditions in the paper: large enough, certain shapes, not every pair of numbers.", 20, { fill: GREY });
  return h; }]);

S.push(["credit", 7, () => {
  let h = text(500, 70, "Who did what", 34);
  const rows = [
    ["The puzzle, and the stronger kind of numbering", "Ringel, Kotzig and Rosa; Rosa 1967"],
    ["These lobsters can all be numbered", "Younso 2026 (preprint, not peer reviewed)"],
    ["The stronger numbering, for part of them", "Luiz 2018"],
    ["The stronger numbering for the rest, the exact exceptions,\u0001and the chosen ends", "this notebook 2026 (computer-assisted),\u0001using Younso\u2019s method and Kotzig\u2019s joining rule"]];
  let y = 150;
  for (const [what, who] of rows) { const a = what.split("\u0001"), b = who.split("\u0001");
    a.forEach((s, i) => { h += text(500, y + i * 30, s, 25); });
    b.forEach((s, i) => { h += text(500, y + a.length * 30 + i * 27, s, 21, { fill: BLUE }); });
    y += a.length * 30 + b.length * 27 + 30; }
  return h + text(500, 565, "Whether every tree can be numbered is still open.", 26); }]);

const sceneAt = (i, t) => S[i][2](t);

(async () => {
  const frames = [], nf = Math.round(FADE * FPS);                 // [svg, seconds]; equal neighbours are merged
  const push = (h, d) => { const last = frames[frames.length - 1]; if (last && last[0] === h) last[1] += d; else frames.push([h, d]); };
  for (let i = 0; i < S.length; i++) {
    const [name, dur] = S[i], end = sceneAt(i, dur);
    for (let f = 0; f < Math.round(dur * FPS); f++) push(sceneAt(i, f / FPS), 1 / FPS);
    const next = sceneAt((i + 1) % S.length, 0);
    if (name === "puzzle") continue;                              // the next scene starts from the same picture and moves it
    for (let f = 1; f < nf; f++) { const u = f / nf;              // fade out, then in, so two texts never overlap
      push(u < 0.5 ? `<g opacity="${1 - 2 * u}">${end}</g>` : `<g opacity="${2 * u - 1}">${next}</g>`, 1 / FPS); }
  }
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "everyone-")), b = await chromium.launch(), pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.setContent(`<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:#fff}svg{display:block}text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}</style><svg id="s" width="${W}" height="${H}"></svg>`);
  const shoot = async (h, f) => { await pg.evaluate(x => { document.getElementById("s").innerHTML = x; }, h); await pg.screenshot({ path: f }); };
  let list = "";
  for (let i = 0; i < frames.length; i++) { const f = path.join(tmp, String(i).padStart(4, "0") + ".png");
    await shoot(frames[i][0], f); list += "file '" + f + "'\nduration " + frames[i][1].toFixed(2) + "\n"; }
  const stills = process.argv[2];
  if (stills) for (let i = 0; i < S.length; i++) await shoot(sceneAt(i, S[i][1]), path.join(stills, (i + 1) + "_" + S[i][0] + ".png"));
  await shoot(sceneAt(S.findIndex(s => s[0] === "result"), 5.5), "figures/paper_for_everyone_result.png");
  await b.close(); fs.writeFileSync(path.join(tmp, "list.txt"), list);
  const out = "figures/paper_for_everyone.gif";
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(tmp, "list.txt"), "-fps_mode", "vfr",
    "-vf", "split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none",
    "-final_delay", String(Math.round(frames[frames.length - 1][1] * 100)), "-loop", "0", out]);
  console.log((frames.reduce((a, f) => a + f[1], 0)).toFixed(1), "s,", Math.round(fs.statSync(out).size / 1024), "KB");
})();
